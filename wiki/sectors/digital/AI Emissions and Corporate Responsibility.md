---
title: "AI Emissions and Corporate Responsibility"
category: sectors
tags: ["#ai", "#digital", "#energy", "#esg", "#carbon"]
theme: [digital]
subject: [ai]
kind: explainer
place: [world]
for: work
sources: ["Watershed, Eric Nevalsky & Steven Watson, 2025. https://watershed.com", "Leitmotiv, 3 December 2026. https://leitmotiv.digital/publications/leading-ai-company-openai-faces-legal-action-over-climate-impact"]
created: 2026-06-04
updated: 2026-12-21
cover_image: "https://images.unsplash.com/photo-1544197150-b99a580bb7a8?fm=jpg&q=80&w=1600&fit=crop"
cover_credit: "Jordan Harrison | https://unsplash.com/@jouwdan"
summary: AI emissions, LLM carbon footprint, GPU electricity, inference vs training, data centres, Jevons paradox, AI procurement, vendor evaluation, renewable energy, PPA, REC, scope 2, carbon intensity, grid decarbonisation, AI and sustainability, measuring AI emissions, token count, model ID, corporate sustainability, AI efficiency, right-sizing models, context stuffing, sustainability AI tools, OpenAI, ClientEarth, Leitmotiv, UN human rights complaint, emissions disclosure
related:
  - FACTS about AI, Emissions impacts and mitigation potential
  - ai-data-centre-energy-crisis
  - data-centers-environmental-footprint-us-2021
  - What is JEVONS Paradox
  - IRELAND Data Centre Dilemna
---

# AI Emissions and Corporate Responsibility

## What it is

This page explains where AI emissions come from, how large they are, and what companies can do about them. The source is a 2025 guide by Watershed, a corporate sustainability platform. It is aimed at sustainability leaders who want to get ahead of AI's growing carbon footprint before it becomes a material issue in their reporting.

The finding that surprises most people is about where the emissions sit. **Inference**, the act of running a model, accounts for over 90% of total AI lifecycle emissions. Training gets most of the attention, but it happens once, while inference happens millions of times a day. By comparison, training is a rounding error.

## Where AI emissions come from

AI emissions are almost entirely electricity: **around 80.9% from powering GPUs** during inference, about 17.8% from other data centre infrastructure, and just 1.3% from GPU manufacturing. A single LLM query uses roughly 0.24 Wh of electricity, which works out at about 0.1 to 0.3 g CO₂e on the average US grid. A heavy user running 100 queries a day generates around 3 kg CO₂e a year, less than the emissions from half a kilogram of beef.

In practice, this means AI emissions grow with use and depend on how clean the local grid is. That also means they can be cut by cleaning up the electricity. Cement and steel are different: there, fossil fuels are a chemical input as well as an energy source.

## The Jevons Paradox problem

AI models are becoming more efficient per query. Google's Gemini saw a **33x reduction in energy per query** from 2024 to 2025. But efficiency makes AI cheaper, cheaper AI gets used more, and more use pushes total electricity demand up. This is the [Jevons Paradox](../energy/What%20is%20JEVONS%20Paradox.md). Total AI energy demand is projected to triple by 2030, even as each query becomes more efficient. The worry is not any single query. It is the whole system's energy use growing faster than clean supply.

Data centres are also being built faster than renewable energy can come online. Goldman Sachs projects that **60% of new data centre power** this decade will come from natural gas. In 2025 alone, 1,891 energy projects (266 GW) were cancelled in the US, and 93% of them were clean energy.

## Responsible procurement as climate strategy

Most AI emissions are decided upstream: by where data centres are, what electricity they use and how efficiently they run. Companies cannot control how a model is built, but they can choose their vendors. Watershed sees procurement as the biggest lever sustainability leaders have.

When comparing AI or cloud providers, the guide suggests looking at infrastructure transparency (can they disclose region-level emissions factors and methodology?), clean energy strategy (hourly versus annual matching, power purchase agreements versus unbundled renewable energy certificates), and long-term commitments (carbon removal purchases, data centre efficiency roadmaps). Choosing a data centre region with cleaner grid electricity can **reduce operational AI emissions by 30 to 80%** straight away.

## Measuring AI emissions

There is no globally accepted standard for measuring AI emissions yet. The most useful data points are region and location, which matter most because grid carbon intensity varies hugely from place to place, and model ID, because different models need very different amounts of computing. Token count is the next most useful: a good proxy for computing, though turning it into energy needs assumptions. Spend-based estimates are a fallback. Latency is a poor proxy.

## When disclosure is demanded: the OpenAI complaint
<!-- tag: company-evaluations -->

The lack of a measuring standard leaves the biggest AI companies largely free to say little. In December 2026, ClientEarth and Leitmotiv asked the UN Human Rights Council to clarify what OpenAI owes the public on climate. Leitmotiv's own estimate puts emissions linked to OpenAI at about 115.78 million tonnes of CO2 equivalent between 2026 and 2030, roughly the yearly emissions of Norway and Ireland combined, and the complaint notes the company has published no plan to reduce them. It is a sign that disclosure may increasingly be demanded through legal routes as well as asked for by customers ([ClientEarth and Leitmotiv complaint](../../sources/openai-un-complaint-clientearth-leitmotiv-2026.md)).

## Summary findings

- More than 90% of AI lifecycle emissions come from inference (usage), not training or hardware.
- A single LLM query equals roughly 0.1 to 0.3 g CO₂e. A heavy user generates around 3 kg CO₂e a year, less than half a kilo of beef.
- AI energy demand is projected to triple by 2030 because of the Jevons Paradox, despite each query becoming more efficient.
- 60% of new data centre power this decade is projected to come from natural gas, not renewables (Goldman Sachs).
- Choosing a lower-carbon data centre region can cut AI emissions by 30 to 80% immediately.
- No global standard exists for measuring AI emissions. Region and model ID are the most important data points.
- Only 25% of sustainability teams currently estimate or report AI emissions.

## Sources

- Watershed, Eric Nevalsky and Steven Watson, 2025. https://watershed.com
- Leitmotiv, "Leading AI company OpenAI faces legal action over climate impact", 3 December 2026. https://leitmotiv.digital/publications/leading-ai-company-openai-faces-legal-action-over-climate-impact
