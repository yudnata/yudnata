# Yudnata’s profile cards

[View the profile](https://github.com/yudnata) · [Refresh the cards](https://github.com/yudnata/yudnata/actions/workflows/profile.yml)

Edit [content.py](content.py) for links, work and education. The [banner](intro.py), [experience and skills](portfolio.py) and [compact layouts](compact.py) are drawn as static SVGs. The charts share one image where they point to the same link. GitHub selects the compact version on screens up to 740 pixels wide. Each image has a text alternative and a separate link.

[GitHub Actions](../.github/workflows/profile.yml) rebuilds the profile daily, on manual runs and after changes to the generator on main. The workflow uses the repository’s built-in token. It commits only changes to the generated [README](../README.md) and [cards](cards/).

## Preview locally

Use Python 3.12 and an authenticated GitHub CLI. Run these commands from the repository root.

```sh
python -m pip install -r profile/requirements.txt
python -m unittest discover -s profile
python profile/build.py
```

Use `python profile/build.py --offline` to reuse the last local response. The cache stays on your machine.

## How the numbers work

- Daily counts come from GitHub’s contribution calendar since 2023. They include anonymous contributions shown on the profile. A streak is a run of consecutive dates with at least one contribution.
- The activity grid covers the current week and the preceding 25 weeks. Its percentage counts days with activity, through today. The weekday chart combines all years.
- Repository counts include public repositories owned by yudnata, excluding forks. The language breakdown counts each repository with a detected primary language once. Percentages are rounded independently.
- The recent list shows the last three repositories pushed to, excluding this profile.

The card layout was inspired by [Ilham Ramadhan’s GitHub profile](https://github.com/ilramdhan). The illustrations and renderer were made for Yudnata. The star comes from [yudnata.tech](https://github.com/yudnata/portfolio-website/blob/main/public/favicon/star.svg). [Bricolage Grotesque](https://github.com/ateliertriay/bricolage) is included under the [SIL Open Font License](fonts/OFL.txt).
