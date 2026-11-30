# Power Hungry: charts

Charts for the ArcGIS StoryMap *Power Hungry: Where AI Gets Its Energy, and What Else It Could Power* (CU Boulder, Project 3, Group 5).

- `ai_question_footprint.html`: interactive, linked Altair/Vega-Lite chart of electricity and water per AI question. It has a prompt-length filter, a legend filter, and click-to-follow linking between the two charts.
- `img/`: static charts used in the story.
- `linked.py`: builds the Vega-Lite spec (`data/ai_question_footprint.vl.json`). `wrap.py` wraps that spec in the HTML page.

Sources: Jegham et al., "How Hungry is AI?" (arXiv 2505.09598 v6, Table 4); IEA and Ember via Our World in Data.
