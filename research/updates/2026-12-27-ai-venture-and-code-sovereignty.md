# 27 December 2026 — AI venture financing and code sovereignty

**Review and retrieval date: 27 December 2026.** This append-only release separates a newly published report from previously published evidence newly identified during the review. It supplements the [20 December update](2026-12-20-policy-talent-and-commercial-evidence.md) and the existing [baseline](../baseline.md).

## New publication: AI venture financing

On 21 December 2026, Saudi Venture Capital (SVC) announced its report *The Evolution of the AI VC Landscape in Saudi Arabia*, with contributions from SDAIA and HUMAIN, through the [Saudi Press Agency release](https://www.spa.gov.sa/en/N2761523).

- Calendar 2020: USD 4 million in venture financing across 6 AI deals.
- Calendar 2025: USD 232 million across 70 AI deals, the highest annual funding amount since the provider's dataset began in 2020.
- During 1 January 2020–16 September 2026, 84% of AI venture deals were at pre-seed or seed stages. This is a share of deals, not capital, and covers a partial 2026 period.

Using the source's rounded inputs, the 2025 funding amount is approximately 58 times the 2020 amount (232 / 4); the deal count is approximately 11.7 times (70 / 6). No annual series is inferred from two endpoints.

**Scope and uncertainty:** This is the provider's AI financing cohort, not all software-product companies, startup births, revenue, exports, domestic value added or equity valuations. The official announcement does not explain the complete treatment of undisclosed rounds or precise inclusion criteria. The [linked original report](https://svc.com.sa/wp-content/uploads/The_Evolution_of_AI_VC_Landscape_in_Saudi_Arabia_EN.pdf) could not be retrieved directly in this review; do not assume the reported amounts are entirely disclosed cash transactions. Do not combine this cohort with the existing all-sector SVC/MAGNiTT or WIPO series, or infer a software unicorn count. Early-stage concentration indicates the composition of financing events; whether firms subsequently scale, commercialize or export is an open empirical question.

## Previously published, newly incorporated: government FOSS governance

[Council of Ministers Decision 394 in the official Umm Al-Qura gazette](https://www.uqn.gov.sa/decisions-and-regulations/4002236), dated 9 Jumada Al-Awwal 1448 AH and published 30 October 2026, abolished the National Committee for Free and Open-Source Government Software and amended clause four of Decision 14 of 1443 AH.

Under the amended clause, the Digital Government Authority follows implementation of the government FOSS rules, supports repository development and management, and monitors barriers and proposed solutions. The National Cybersecurity Authority follows implementation of the cybersecurity provisions within its own mandate. This is a published institutional change, not the December draft consultation.

The [December draft controls](https://istitlaa.scbc.gov.sa/ar/Transportation/DGA/controlsfreeandpensourcesoftware/Pages/default.aspx) were rechecked on 27 December; no final adoption was verified. The previously reported consultation closing date remains 13 January 2027. Neither instrument establishes a self-service code host for the general public or unrelated private-sector software projects.

## Newly identified commercial product: HimaGit

The [HimaTech product page](https://himatech.sa/en/solutions/himagit/) identifies HimaGit as a Git repository solution from a Riyadh-based technology company. The page indicates a November 2026 content update; the original product launch date is unknown. The vendor describes isolated deployments, traceability of repository copies, backup procedures and possible local Saudi hosting under project-specific arrangements.

- Operator: HimaTech, as identified on the vendor page. Ultimate ownership and the origin of underlying software/IP were not independently verified.
- Hosting: Saudi-local or customer-environment deployment is offered according to the vendor; actual storage, backup regions and key custody depend on contractual and technical arrangements.
- Access: the [linked sign-in page](https://git.himmafile.app/user/login) was publicly reachable during the review, but its retrieved view displayed no registration option. Individual and general private-business self-service eligibility, repository visibility controls and pricing remain unverified. No account was created and no code was uploaded.
- Government support: no specific endorsement, subsidy or official certification was verified. The vendor explicitly distinguishes its control-alignment offering from regulatory certification.

**Classification:** a newly documented commercial sovereign-deployment option, not proof of a nationally available GitHub-equivalent public hosting service. This narrows the evidence gap identified in the [sovereignty benchmark](../source-code-sovereignty.md) without establishing that all Saudi developers can host proprietary code in-country on a managed service. Deployment claims are vendor-reported, not independently audited.

## Other monitored indicators

- **Developer activity and density:** the [upstream pinned-source comparison](https://github.com/github/innovationgraph/compare/c8b595d6901196db5e155c48f65b346615737ceb...8d31adc0dd85e8580c2e4659a3c5ddc888abdc44) showed six subsequent commits with only Pipfile.lock changed in the net comparison. No change to developers.csv was returned; Q2 2026 remains the published benchmark vintage used here. No historical counts, population denominators or ranks are recalculated.
- **Computing and AI graduates:** official announcements were searched; no newer comparable annual degree-completion series was verified. Short-course participants and training targets are not degree graduates.
- **Product companies and unicorns:** no newly verified dated billion-dollar equity valuation for a Saudi software-product company was identified in this review. This does not imply none exists.
- **Economic output and exports:** searches of GASTAT releases and related official announcements did not establish a newer software-only GVA or comparable computer-services export series. The detailed GDP classification announcement was already covered last week. Existing pinned economic comparisons remain unchanged.

## Reproduction and maintenance

The source register [research-sources.csv](../../data/research-sources.csv) contains five additional source IDs for this release. The funding and deal multiples can be reproduced by the divisions shown above; no new model, Markdown table, chart or comparative dataset is introduced. Existing charts, historical data, sortable tables, settings and licenses are unchanged. Direct repository access via git was blocked by DNS resolution in the execution environment, so full Python verification could not be executed. Source-register append and arithmetic were checked separately; no full regression pass is claimed.
