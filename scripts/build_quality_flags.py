"""Build auditable Silver flag tables from immutable Bronze and temporal Silver.
Run from the repository root: python scripts/build_quality_flags.py
Boolean flags: 1=true, 0=false; blank=not assessable. Dates are ISO.
"""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
B, S = ROOT/'data/bronze', ROOT/'data/silver'
read = lambda path: pd.read_csv(path, dtype=str, keep_default_na=False)
meta, raw, owners, targets = [read(B/f'{n}.csv') for n in ['deals_meta','deals_snapshot','owners','targets']]
temporal = read(S/'deals_snapshot_temporal.csv')
scenario = read(S/'targets_scenario.csv')
closed = ['Closed Won','Closed Lost']
keys = ['deal_id','snapshot_date']
for df, key in [(meta,['deal_id']),(raw,keys),(owners,['owner_id']),(targets,['quarter','owner_id']),(temporal,keys),(scenario,['quarter','owner_id'])]:
    assert not df.duplicated(key).any() and df[key].ne('').all().all()
for df in (meta,raw,targets):
    assert df.owner_id.isin(owners.owner_id).all()
assert raw.deal_id.isin(meta.deal_id).all()
assert raw.drop(columns='close_date').equals(temporal[raw.columns].drop(columns='close_date'))
assert raw.close_date.equals(temporal.close_date_raw)
assert targets.equals(scenario[targets.columns])
creation = pd.to_datetime(raw.deal_id.map(meta.set_index('deal_id').created_date))
invalid = pd.to_datetime(raw.close_date).lt(creation)
assert temporal.dq_close_before_creation.eq('True').equals(invalid)
assert temporal.close_date.eq('').equals(invalid)
assert raw.loc[~invalid,'close_date'].equals(temporal.loc[~invalid,'close_date'])
assert len(raw) == len(temporal)

# Coverage: one row per deal. Comparisons are unavailable for deals without history.
h = raw.sort_values(keys)
g = h.groupby('deal_id',sort=False)
first, last = g.first(), g.last()
cutoff = raw.snapshot_date.max()
m = meta[['deal_id']].copy()
m['snapshot_count'] = m.deal_id.map(g.size()).fillna(0).astype(int)
m['first_snapshot_date'] = m.deal_id.map(first.snapshot_date).fillna('')
m['last_snapshot_date'] = m.deal_id.map(last.snapshot_date).fillna('')
m['last_observed_stage'] = m.deal_id.map(last.stage).fillna('')
m['last_observed_forecast_category'] = m.deal_id.map(last.forecast_category).fillna('')
m['snapshot_cutoff'] = cutoff
has = m.snapshot_count.gt(0)
m['has_snapshot'] = has.astype(int)
m['created_after_snapshot_cutoff'] = meta.created_date.gt(cutoff).astype(int)
for col, mask in [('dq_stage_differs_from_meta',m.last_observed_stage.ne(meta.deal_stage)),('dq_forecast_differs_from_meta',m.last_observed_forecast_category.ne(meta.forecast_category)),('dq_open_history_ends_before_cutoff',m.last_snapshot_date.lt(cutoff)&~m.last_observed_stage.isin(closed))]:
    m[col] = mask.astype('Int64').where(has)

# Snapshot quality: retain original row order and key; use treated dates for eligibility.
s = temporal.copy().sort_values(keys)
role = owners.set_index('owner_id')
d = pd.to_datetime(s.snapshot_date)
start = pd.to_datetime(s.owner_id.map(role.role_start_date))
end = pd.to_datetime(s.owner_id.map(role.role_end_date))
prior = s.groupby('deal_id',sort=False)
prev_stage = prior.stage.shift()
prev_amount = pd.to_numeric(prior.amount.shift())
prev_close = pd.to_datetime(prior.close_date.shift())
cur_close = pd.to_datetime(s.close_date)
cur_raw_close = pd.to_datetime(s.close_date_raw)
weekly = d.groupby(s.deal_id).diff().dt.days.eq(7)
open_now = ~s.stage.isin(closed)
open_prev = prev_stage.notna() & ~prev_stage.isin(closed)
flags = s[keys].copy()
flags['dq_before_role_start'] = d.lt(start).astype(int)
flags['dq_after_role_end'] = d.gt(end).astype(int)
flags['dq_outside_role_period'] = (d.lt(start)|d.gt(end)).astype(int)
flags['dq_amount_change_after_closed'] = (prev_stage.isin(closed)&pd.to_numeric(s.amount).ne(prev_amount)).astype(int)
flags['dq_open_overdue_raw'] = (open_now & cur_raw_close.lt(d)).astype(int)
flags['dq_closed_future_close_raw'] = (~open_now & cur_raw_close.gt(d)).astype(int)
flags['eligible_slippage_dates'] = (weekly & cur_close.notna() & prev_close.notna()).astype(int)
flags['eligible_slippage'] = (flags.eligible_slippage_dates.eq(1)&open_now&open_prev).astype(int)
flags = flags.sort_index()

# Quarterly target quality: inclusive dates; no prorating; original and scenario unchanged.
t = targets[['quarter','owner_id']].copy()
q = pd.PeriodIndex(t.quarter.str.replace(' ','',regex=False),freq='Q')
qs, qe = pd.Series(q.start_time), pd.Series(q.end_time.normalize())
start = pd.to_datetime(t.owner_id.map(role.role_start_date))
end = pd.to_datetime(t.owner_id.map(role.role_end_date))
pre, post = qe.lt(start), qs.gt(end)
partial = ~(pre|post) & (qs.lt(start)|qe.gt(end))
t['role_coverage'] = np.select([pre,post,partial],['anterior','posterior','parcial'],default='integral')
t['dq_target_outside_role'] = (pre|post).astype(int)
t['dq_target_partial_role'] = partial.astype(int)
t['eligible_official_target'] = 0

for name, df, original, key in [('deals_meta_quality_flags',m,meta,['deal_id']),('deals_snapshot_quality_flags',flags,raw,keys),('targets_quality_flags',t,targets,['quarter','owner_id'])]:
    assert df[key].equals(original[key]) and len(df)==len(original)
    assert not df.duplicated(key).any()
    assert original.merge(df,on=key,validate='one_to_one',how='inner')[original.columns].equals(original)
    df.to_csv(S/f'{name}.csv',index=False,lineterminator='\n')
    assert read(S/f'{name}.csv')[key].equals(original[key])
    print(name,len(df),df.select_dtypes(include='number').sum().to_dict())
print('role_coverage:',t.role_coverage.value_counts().to_dict())
print('weekly pairs:',int(weekly.sum()),'valid date pairs:',int(flags.eligible_slippage_dates.sum()))
print('open to open pairs:',int((weekly&open_now&open_prev).sum()))
print('cutoff rows:',raw.snapshot_date.eq(cutoff).sum(),'open cutoff:',(raw.snapshot_date.eq(cutoff)&~raw.stage.isin(closed)).sum())
print('amount changes:',int((prev_amount.notna()&pd.to_numeric(s.amount).ne(prev_amount)).sum()),'closed changes:',int(flags.dq_amount_change_after_closed.sum()))
