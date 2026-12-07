# Example luggage tags

One file per tag. All organizations are fictional. See [../README.md](../README.md) for the
fields and [../luggage-tag.schema.json](../luggage-tag.schema.json) for the schema.

## Cases TechSoup's samples don't cover

| File | What it shows |
|---|---|
| [nyando-womens-water-group.yaml](nyando-womens-water-group.yaml) | A village group with no registration or website, known through local references |
| [eastside-youth-media-lab.yaml](eastside-youth-media-lab.yaml) | A fiscally sponsored project with no registration of its own; the sponsor is a reference |
| [alder-township-toy-drive.yaml](alder-township-toy-drive.yaml) | A small volunteer group that files the IRS e-Postcard (990-N), with no references |

## TechSoup's 15 sample backpacks

Drafted from [okf-civic-sample](https://github.com/TechSoup/okf-civic-sample). TechSoup's names
keep their `synthetic-` prefix, as TechSoup asks.

| File | Country | Registration | Website | References |
|---|---|---|---|---|
| [synthetic-black-mountain-workforce-partnership.yaml](synthetic-black-mountain-workforce-partnership.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-central-valley-farmworker-law-center.yaml](synthetic-central-valley-farmworker-law-center.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-corporacion-rio-vivo.yaml](synthetic-corporacion-rio-vivo.yaml) | CO | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-crescent-city-career-lab.yaml](synthetic-crescent-city-career-lab.yaml) | US | yes | yes | TechSoup: PENDING RE-VALIDATION — the determination on file has expired |
| [synthetic-cumberland-gap-health-cooperative.yaml](synthetic-cumberland-gap-health-cooperative.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-eastside-harvest-collective.yaml](synthetic-eastside-harvest-collective.yaml) | US | yes | yes | TechSoup: ELIGIBLE — with one open flag |
| [synthetic-frogtown-community-table.yaml](synthetic-frogtown-community-table.yaml) | US | yes | yes | TechSoup: APPROVE, 88% confidence (MODERATE) |
| [synthetic-fundacja-prawo-i-schronienie.yaml](synthetic-fundacja-prawo-i-schronienie.yaml) | PL | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-gulf-corridor-justice-project.yaml](synthetic-gulf-corridor-justice-project.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-motor-city-trades-institute.yaml](synthetic-motor-city-trades-institute.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-north-star-immigrant-defense.yaml](synthetic-north-star-immigrant-defense.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-nyando-community-health-trust.yaml](synthetic-nyando-community-health-trust.yaml) | KE | yes | yes | TechSoup: INSUFFICIENT EVIDENCE — no determination reached |
| [synthetic-riverbend-air-alliance.yaml](synthetic-riverbend-air-alliance.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-sierra-foothills-community-health.yaml](synthetic-sierra-foothills-community-health.yaml) | US | yes | yes | TechSoup: ELIGIBLE |
| [synthetic-valle-verde-food-network.yaml](synthetic-valle-verde-food-network.yaml) | US | yes | yes | TechSoup: ELIGIBLE |

| Tag field | Taken from the TechSoup bundle |
|---|---|
| `name` | `title` in the main record |
| `country` | `registration_country` |
| `registration` | `registration`: the scheme and the ID |
| `website` | `resource`, the org's website |
| `references` → `name` | `verifiable_by` ("who you can ask") |
| `references` → `comment` | the status line of TechSoup's simulated verification |

## License

Derived from [TechSoup/okf-civic-sample](https://github.com/TechSoup/okf-civic-sample)
(commit `85dd8c1`), © TechSoup, licensed
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This folder is shared under
CC BY-SA 4.0.
