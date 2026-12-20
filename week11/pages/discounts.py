# Diagnose: "How do discounts affect profit?"
# Squiggle: a DOWN step from Products - why do some lines lose money? Discounts.

import streamlit as st
from utils import load_data, kpis

df = load_data()
latest = df['order_year'].max()
d = df[df['order_year'] == latest]

st.title('How do discounts affect profit?')
st.caption(f'Superstore order lines, {latest}. Discounted = discount above 0. '
           'Margin = total profit / total sales. The gap is in percentage points.')

disc = d[d['discount'] > 0]
full = d[d['discount'] == 0]

share_disc = disc['sales'].sum() / d['sales'].sum()            # share of SALES (money), not of rows
margin_disc = kpis(disc)['margin']
gap_pts = (margin_disc - kpis(full)['margin']) * 100           # percentage points vs full price
n_loss = int((d['profit'] < 0).sum())                          # loss-making order lines (rows)

c1, c2, c3 = st.columns(3, border=True)
c1.metric('Sales sold at a discount', f'{share_disc:.0%}')
c2.metric('Margin on discounted lines', f'{margin_disc:.1%}',
          f'{gap_pts:+.1f} pts vs full price',                 # first character sets the arrow
          delta_color='blue' if gap_pts >= 0 else 'orange')    # blue = good, orange = needs attention
c3.metric('Loss-making order lines', f'{n_loss:,}')
