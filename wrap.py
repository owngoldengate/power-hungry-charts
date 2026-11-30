spec=open('/mnt/user-data/outputs/interactive/ai_question_footprint.json').read()
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Question Footprint</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/vega@6.4.0"></script>
<script src="https://cdn.jsdelivr.net/npm/vega-lite@6.4.1"></script>
<script src="https://cdn.jsdelivr.net/npm/vega-embed@7.4.0"></script>
<style>
  html,body{margin:0;background:#fcfcfb;color:#0b0b0b;font-family:Inter,Helvetica,Arial,sans-serif}
  #wrap{max-width:900px;margin:0 auto;padding:8px 16px 16px}
  #vis{display:flex;flex-direction:column;width:100%}
  #vis .vega-bindings{order:-1;margin:4px 0 6px 12px;font-size:14px;color:#52514e}
  #vis .vega-bind{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center}
  #vis .vega-bind-name{font-weight:600;color:#0b0b0b}
  #vis .vega-bind-radio{display:flex;flex-wrap:wrap;gap:6px 8px}
  #vis .vega-bind-radio input{position:absolute;opacity:0;width:1px;height:1px}
  #vis .vega-bind-radio label{border:1px solid #d6d5cf;border-radius:999px;padding:5px 12px;cursor:pointer;background:#fff;color:#0b0b0b;font-size:13px}
  #vis .vega-bind-radio label:has(input:checked){background:#0b0b0b;color:#fff;border-color:#0b0b0b}
  #vis .vega-bind-radio label:has(input:focus-visible){outline:2px solid #2a78d6;outline-offset:2px}
  #vis svg{max-width:100%;height:auto}
  .note{font-size:11.5px;color:#898781;margin:6px 12px 0;line-height:1.5}
  #vg-tooltip-element{font-family:Inter,Helvetica,Arial,sans-serif;font-size:12px}
</style></head>
<body><div id="wrap"><div id="vis"></div>
<p class="note">Electricity: Jegham et al., &ldquo;How Hungry is AI? Benchmarking Energy, Water, and Carbon Footprint of LLM Inference,&rdquo; arXiv 2505.09598 v6 (Nov 2025), Table 4. Water and CO&#8322; were calculated by our group from those figures. The cloud for each model is the paper&rsquo;s assumption, not confirmed by the companies. Prompt sizes in tokens (about &frac34; of a word each): Short 100 in / 300 out, Medium 1,000 / 1,000, Long 10,000 / 1,500. Some models were not tested with Long prompts.</p></div>
<script>
const spec = SPEC;
vegaEmbed('#vis', spec, {actions:false, renderer:'svg'}).catch(console.error);
</script></body></html>'''.replace('SPEC',spec)
open('/mnt/user-data/outputs/interactive/ai_question_footprint.html','w').write(html)
