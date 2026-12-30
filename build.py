import re
import csv, json, io
from library import LIB
def load(fn):
    note=[];rows=[]
    with open('data/'+fn) as f:
        lines=f.read().splitlines()
    body=[l for l in lines if not l.startswith('#')]
    note=' '.join(l.lstrip('# ').strip() for l in lines if l.startswith('#'))
    r=list(csv.reader(body))
    return note,r[0],r[1:]
REG=[
 ("mbi","Media Buyer Index — weekly channel deltas","mbi_new.csv","Newsletter + X, weekly, Dec 2025–Oct 2026","Week-over-week % change by platform. Budget share is absolute %. Before the week of 05/03/2026 shares exclude 'All other platforms' and share Δ is a relative % change; from 05/03 share Δ is percentage points."),
 ("meta_cpm","Meta weekly CPM and YoY, Jan 2025 – Nov 2026 (digitised from chart)","meta_cpm_weekly_approx.csv","Newsletter 2026-10-22 / X 2026-10-20, X 2026-12-07",None),
 ("dtc_research","Direct to Consumer survey research: Invisible Shelf, Beyond the Discount, Reactive Loop, Inside Q4 2025","dtc_research.csv","directtoconsumer.co report pages and newsletter",None),
 ("dtc_teardowns","Direct to Consumer brand teardowns, 2026","dtc_teardowns.csv","DTC Newsletter (Pilothouse)",None),
 ("dtc_topics","Direct to Consumer newsletter topics by month","dtc_topics.csv","DTC Newsletter, 2026 issues",None),
 ("wire_arts","Wire inventory: every article since January 2026","wire_articles.csv","Publisher sites + newsletter inboxes, each weekday",None),
 ("nb_x","Northbeam Meta and market posts on X","nb_x_posts.csv","x.com/northbeam, x.com/BryanBumgardner",None),
 ("meta_wk","Meta weekly CPM, CPC, CTR, CVR, CAC, ROAS, Jan 2025 - May 2026 (digitised)","meta_weekly_h1.csv","X thread 2026-06-24 / Newsletter 2026-06-01",None),
 ("meta_roas_cac","Meta blended ROAS & first-time CAC (read from charts)","meta_roas_cac_weekly_approx.csv","X 2026-10-23 / 2026-10-28",None),
 ("meta_monthly","Meta CPM, CPC, CTR, CVR, 1-day ROAS, CAC (read from H1 charts)","meta_monthly_approx.csv","Newsletter 2026-08-06",None),
 ("lag","Facebook ROAS by Q4 phase (conversion lag)","q4_lag_phases.csv","Newsletter 2026-09-10",None),
 ("bfcm_daily","Cyber Week 2025 by day, YoY","bfcm2025_daily.csv","Newsletter 2026-01-09",None),
 ("bfcm_spend","Spend increase by BFCM period, 2025 vs 2024","bfcm2025_spend_by_period.csv","Blog 2025-12-22",None),
 ("cw2025","Cyber Week 2025 at a glance","cyberweek2025_summary.csv","Blog 2025-12-22",None),
 ("bfcm_industry","BFCM 2025 YoY by industry","bfcm2025_industry.csv","X 2025-12-04",None),
 ("bfcm_pacing","Cyber Five 2024 daily spend pacing","bfcm2024_pacing.csv","Blog 2025-11-07",None),
 ("bfcm_start","When big spenders started BFCM 2024 sales","bfcm2024_sale_start.csv","Blog 2025-11-07",None),
 ("q3_heatmap","Q3 2026 YoY by monthly ad spend & percentile","q3_heatmap.csv","Newsletter 2026-10-22",None),
 ("h1_dist","H1 2026 YoY distribution (all advertisers)","h1_distribution.csv","Newsletter 2026-08-06",None),
 ("h1_spend","H1 2026 YoY by monthly ad spend & percentile","h1_spend_level.csv","Newsletter 2026-08-06",None),
 ("h1_rev","H1 2026 YoY by company revenue & percentile","h1_revenue_band.csv","Newsletter 2026-08-06",None),
 ("h1_aov","H1 2026 YoY by AOV & percentile","h1_aov.csv","Newsletter 2026-08-06",None),
 ("q3_aov","Q3 2026 YoY by AOV & percentile","nb_aov_q3_2026.csv","X 2026-11-11 (Northbeam Benchmarks chart)",None),
 ("monthly_yoy","Monthly median YoY, all businesses (assembled)","monthly_median_yoy.csv","Blog + Newsletter, multiple",None),
 ("may_retro","May 2026 aggregate YoY","may_retro.csv","Newsletter 2026-06-22",None),
 ("may_meta","May 2026 Meta spend change by spend band","may_meta_spend_by_band.csv","Newsletter 2026-06-22",None),
 ("may_meta_bars","May 2026 Meta average metric changes","may_meta_bars.csv","Newsletter 2026-06-22",None),
 ("may_aov","May 2026 YoY by AOV band","may_aov.csv","Newsletter 2026-06-22",None),
 ("q1_share","Share of tracked ad spend, Q1 2025 vs Q1 2026","q1_share_of_wallet.csv","Newsletter 2026-06-22",None),
 ("april_retro","April 2026 aggregate YoY","april_retro.csv","Newsletter 2026-05-13",None),
 ("april_spend","April 2026 median revenue change by spend band","april_rev_by_spend_band.csv","Newsletter 2026-05-13",None),
 ("april_rev_band","April 2026 YoY by revenue band","april_rev_band.csv","Newsletter 2026-05-13",None),
 ("april_aov","April 2026 YoY by AOV band","april_aov.csv","Newsletter 2026-05-13",None),
 ("jan2026","January 2026 benchmarks: median vs P75","jan2026_benchmarks.csv","Blog 2026-02-18",None),
 ("feb_size","February 2026 by company size","feb2026_size.csv","Blog 2026-03-13",None),
 ("amazon","Amazon Ads by spend tier, Feb 2026","amazon_feb2026.csv","Blog 2026-03-27",None),
 ("size_2025","2025 spend & revenue by company size","size_2025.csv","Blog 2026-02-04",None),
 ("verticals_2025","2025 median performance by vertical","verticals_2025.csv","Blog 2026-02-11",None),
 ("vertical_mix","Q1 2026 wallet share & creative volume by vertical","vertical_mix_q1_2026.csv","X 2026-06-05",None),
 ("ads_launched","Meta ads launched per month by spend level, 2025","fb_ads_launched_2025.csv","Blog 2026-02-18",None),
 ("emerging","Fastest-growing emerging platforms, H1 2026","emerging_platforms_h1.csv","X 2026-07-14",None),
 ("ai_search","AI share of organic search visits & revenue (read from chart)","ai_search_share_approx.csv","Newsletter 2026-08-13",None),
 ("creative","Creative volume & testing benchmarks","creative_benchmarks.csv","Newsletter + Blog, 2025-2026",None),
 ("events","Calendar events used on weekly charts","events.csv","Retail calendar",None),
 ("tiktok_cvr","TikTok 1-day click CVR (read from chart)","tiktok_cvr_approx.csv","Newsletter 2026-05-21",None),
 ("meta_earn","Meta quarterly ad impressions & price per ad","meta_earnings.csv","Meta earnings releases, Q1 2024 – Q3 2026",None),
 ("goog_earn","Alphabet quarterly ad revenue, paid clicks & cost per click","google_earnings.csv","Alphabet 10-Qs and earnings releases, Q1 2024 – Q3 2026",None),
 ("mo_tiers","Motion: creative volume & hit rate by spend tier","motion_tiers.csv","Motion / Runneth Creative Benchmarks 2026",None),
 ("mo_formats","Motion: visual formats by winners & hit rate","motion_visual_formats.csv","Motion / Runneth Creative Benchmarks 2026",None),
 ("mo_hooks","Motion: hooks & headlines by hit rate","motion_hooks.csv","Motion / Runneth Creative Benchmarks 2026",None),
 ("mo_assets","Motion: asset types by hit rate","motion_assets.csv","Motion / Runneth Creative Benchmarks 2026",None),
 ("mo_bfcm_hw","Motion: Health & Wellness BFCM 2025 over-index","motion_bfcm_hw.csv","Runneth BFCM 2026 planner",None),
 ("mo_ai","Motion: AI use by creative-strategy stage","motion_ai.csv","Thumbstop Pulse, Nov 2025",None),
 ("rn_ads","Runneth Weekly Trending Ads (apparel, sports & fitness, retail, accessories)","runneth_trending_ads.csv","Runneth trending pages via Supabase tr_ads, weekly from 2 Nov 2026",None),
 ("mo_trending","Motion: top 30 ads this week (weekly snapshots)","motion_trending.csv","motionapp.com/trending, weekly",None),
 ("tw_bfcm","Triple Whale BFCM 2025 weekend totals","tw_bfcm2025.csv","Triple Whale, Dec 2025",None),
 ("bfcm_live","BFCM 2026 live log","bfcm2026_live.csv","Scheduled update, 24 Nov – 2 Dec 2026",None),
 ("bfcm_sched","BFCM 2026: what lands when","bfcm2026_schedule.csv","Newsroom",None),
 ("q3_rev","Q3 2026 YoY by company revenue & percentile","q3_revenue_band.csv","X 2026-10-24",None),
 ("tw_weekly","Triple Whale benchmarks, weekly snapshots","tw_benchmarks_weekly.csv","benchmark.triplewhalelabs.com, weekly from 28 Oct 2026",None),
 ("haus_ch","Haus incrementality benchmarks by channel","haus_channels.csv","Haus research reports, 2025-2026",None),
 ("haus_ia","Meta Incremental Attribution vs standard (Haus)","haus_ia.csv","Haus / Olivia Kory, X, Jul & Oct 2026",None),
 ("haus_rep","Which Meta number tracks holdout lift (Haus)","haus_meta_reporting.csv","Haus, X, 9 Oct 2026",None),
 ("haus_7dc","7-day click purchases per 100 IA, monthly (Haus)","haus_7dc_per_ia.csv","Haus, X, 9 Oct 2026",None),
 ("haus_search","Google non-brand text vs shopping incrementality (Haus)","haus_search.csv","Haus, X, 28 Aug 2026",None),
 ("haus_cat","Meta catalog ads incrementality (Haus)","haus_catalog.csv","Haus, X, 25 & 28 Oct 2026",None),
 ("haus_textnow","TextNow YouTube geo test, cumulative lift (Haus)","haus_textnow.csv","Haus, X, 20 Aug 2026",None),
 ("haus_cw","Cyber Week 2025 delayed lift (Haus)","haus_cyberweek2025.csv","Haus report, 11 Dec 2025",None),
 ("haus_app","AppLovin beat rate by quarter (Haus)","haus_applovin.csv","Haus report, 18 Jun 2026; Jul-Nov 2026 from Olivia Kory on X, 18 Nov 2026",None),
 ("haus_sow","Spend share for brands live on AppLovin, Q4 2025 (Haus)","haus_sow_q4_2025.csv","Haus, X, 14 Jan 2026",None),
 ("haus_ttgmv","TikTok GMV Max geo test: revenue lift by sales channel (Haus)","haus_tiktok_gmvmax.csv","Olivia Kory on X, 23 Nov 2026",None),
 ("haus_gpt","ChatGPT Ads geo-lift test for Omnilux (Haus)","haus_chatgpt_ads.csv","Olivia Kory on X, 3 Dec 2026",None),
 ("haus_test26","What each industry tested in 2026: % of brands running an incrementality test, by channel (Haus)","haus_testing_2026.csv","Olivia Kory on X, 29 Dec 2026 (State of Testing 2027, early look)",None),
 ("ctc_mix","CTC Q1 2026 channel mix: platform ROAS vs incremental ROAS","ctc_channel_mix_q1_2026.csv","CTC, Apr 2026",None),
 ("ctc_tier","CTC Q1 2026 channel share by spend tier","ctc_tier_mix_q1_2026.csv","CTC, Apr 2026",None),
 ("ctc_mer","CTC Q1 2026 MER buckets vs contribution margin","ctc_mer_buckets_q1_2026.csv","CTC, Apr 2026",None),
 ("ctc_qoq","CTC channel share Q4 2025 vs Q1 2026","ctc_qoq.csv","CTC, Apr 2026",None),
 ("ctc_dtcci","DTC Consumer Confidence Index, monthly","ctc_dtcci.csv","dtcci.co (CTC x KnoCommerce)",None),
 ("ctc_cpm","CTC portfolio Meta CPM by month","ctc_meta_cpm.csv","CTC, May 2026",None),
 ("ctc_idx","CTC DTC Index headline figures","ctc_index_summary.csv","CTC, 2026",None),
 ("ctc_bfcm","CTC BFCM 2025 results","ctc_bfcm2025.csv","CTC, Dec 2025",None),
 ("ctc_hits","CTC creative hit rates","ctc_creative_hits.csv","CTC, Jul 2026",None),
 ("ctc_cpmr","CTC iROAS by within-brand CPMr quartile","ctc_cpmr.csv","CTC research, Apr 2026",None),
 ("varos_cpm","Varos Meta CPM benchmark snapshots (archive)","varos_meta_cpm_archive.csv","varos.com via Wayback Machine, 2024-2025",None),
 ("fox_q4","Foxwell Founders x Northbeam Q4 2026 survey","fox_q4_2026_survey.csv","foxwelldigital.com, 29 Sep 2026",None),
 ("fox_agency","Foxwell Founders agency surveys 2025 and 2026","fox_agency_survey.csv","foxwelldigital.com / GlobeNewswire",None),
 ("fox_field","Foxwell member field reports","fox_field_reports.csv","foxwelldigital.com blog",None),
 ("li_howland","Curtis Howland LinkedIn posts with data, charts or video (2026)","li_howland_posts.csv","linkedin.com/in/curtishowland, from 2 Nov 2026",None),
 ("howland_ss","Curtis Howland on DTC Marketing: newsletter issues","howland_substack.csv","newsletter.curtishowland.com",None),
 ("howland_bf","68,245 Black Friday 2025 Meta ads, taken apart (Curtis Howland)","howland_bf_ads_2025.csv","Curtis Howland newsletter, 2 Nov 2026",None),
 ("bfcm25f","BFCM 2025 results from primary publishers","bfcm2025_facts.csv","Adobe, Salesforce, Shopify, NRF, Triple Whale, Lebesgue, Klaviyo, Attentive and others",None),
 ("bfcm26o","BFCM 2026 outlook: forecasts, surveys, platform and calendar changes","bfcm2026_outlook.csv","Adobe, NRF, Bain, Deloitte, RCC, Common Thread and others, Sep to Nov 2026",None),
 ("cvol","How many Meta creatives to launch: six sources","creative_volume_2026.csv","Sicard, MHI, Billo, Foxwell, Curtis Howland, Nov 2026",None),
 ("ca26","Canada BFCM 2026: surveys, forecasts and 2025 baselines","canada_bfcm2026.csv","RCC, Deloitte, PwC, Accenture, StatCan, Salesforce and others, Oct to Nov 2026",None),
 ("nbtw","Northbeam and Triple Whale BFCM 2024 and 2025 by day or period","bfcm_nb_tw_days.csv","Northbeam, Triple Whale public releases",None),
 ("pr26","Inputs for the BFCM 2026 projection","bfcm2026_projection_inputs.csv","Northbeam H1 2026, Adobe",None),
 ("wire_heads","Latest headlines on the wire","wire_headlines.csv","RSS / blog listings, weekly",None),
]
DATA={}
for k,t,fn,src,extra in REG:
    note,cols,rows=load(fn)
    if extra: note=(extra+' '+note).strip()
    DATA[k]=dict(title=t,file=fn,source=src,note=note,cols=cols,rows=rows)
tpl=open('template.html').read()
out=tpl.replace('/*__DATA__*/null',json.dumps(DATA,separators=(',',':'))).replace('/*__LIB__*/null',json.dumps(LIB,separators=(',',':'))).replace('/*__HWM__*/null',open('data/howland_meta_charts.json').read()).replace('/*__HWH__*/null',open('data/howland_headlines.json').read()).replace('/*__ANL__*/null',open('data/analysis.json').read()).replace('/*__WHL__*/null',open('data/headlines.json').read()).replace('/*__RDS__*/null',open('data/desk_reads.json').read()).replace('/*__BF26B__*/null',open('data/bfcm2026_briefing.json').read()).replace('/*__CATK__*/null',open('data/canada_takeaways.json').read()).replace('/*__DTCH__*/null',open('data/dtcnl_headlines.json').read()).replace('/*__HWX__*/null',open('data/howland_media.json').read()).replace('/*__BFPRED__*/null',open('data/bfcm2026_predictions.json').read()).replace('/*__HWBF__*/null',open('data/howland_bf_study.json').read()).replace('/*__GLOBE__*/',open('tools/globe/globe.min.js').read().strip())
open('dtc-newsroom.html','w').write(out)
print(len(out))
# GitHub Pages: full document at index.html (site root)
SITE_TITLE='DTC Newsroom: ecommerce marketing news and ad benchmarks'
SITE_DESC='Daily news and benchmarks on direct-to-consumer (DTC) ecommerce marketing: Meta and TikTok ads, CPM, ROAS and CAC trends, BFCM, and research from Northbeam, Common Thread Collective, Haus, Triple Whale, Foxwell and Motion.'
SITE_LD=json.dumps({"@context":"https://schema.org","@graph":[{"@type":"NewsMediaOrganization","name":"DTC Newsroom","url":"https://dtcnewsroom.com/","description":SITE_DESC},{"@type":"WebSite","name":"DTC Newsroom","url":"https://dtcnewsroom.com/","inLanguage":"en","about":"Ecommerce marketing and advertising news"}]})
SITE_HEAD=('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
  f'<title>{SITE_TITLE}</title>\n<meta name="description" content="{SITE_DESC}">\n'
  '<meta name="keywords" content="DTC, ecommerce, marketing news, Meta ads, CPM, ROAS, CAC, BFCM, media buying, benchmarks">\n'
  '<link rel="canonical" href="https://dtcnewsroom.com/">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="DTC Newsroom">\n'
  f'<meta property="og:title" content="{SITE_TITLE}">\n<meta property="og:description" content="{SITE_DESC}">\n<meta property="og:url" content="https://dtcnewsroom.com/">\n'
  f'<meta name="twitter:card" content="summary">\n'
  '<meta name="theme-color" content="#ecebe5">\n<script type="application/ld+json">{SITE_LD}</script>\n')
body=re.sub(r'^\s*<title>[^<]*</title>\s*\n','',out,count=1)
open('index.html','w').write('<!doctype html>\n<html lang="en">\n<head>\n'+SITE_HEAD+'</head>\n<body>\n'+body+'\n</body>\n</html>\n')
