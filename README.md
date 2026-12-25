# Adithya Kumar · GitHub Profile

This repository powers the `adithya6845` GitHub profile page. It contains the profile README, locally hosted visual assets, two small Python generators for SVG artwork, and GitHub Actions workflows that refresh contribution-calendar and contribution-animation assets. It is a presentation and automation repository, not a standalone application.

## Profile

- B.E. CSE (AI/ML) undergraduate at AMC Engineering College, Bengaluru
- Engineer Intern at Vayu Aarambh Innovations
- Focus areas listed in the profile: AI and computer vision, Android, agent tooling, and creative systems
- [LinkedIn](https://www.linkedin.com/in/adithya-kumar-616273346/) · [Portfolio](https://adithya-portfolio-sage.vercel.app/) · [Email](mailto:adithya6845@gmail.com)

## What is included

- A profile landing page with local banner, hackathon, mascot, and field-notes artwork.
- Verified technology badges and links to selected external projects.
- Python scripts that generate `assets/profile-hero.svg` and `assets/hackathon-achievements.svg`.
- Scheduled GitHub Actions workflows for 3D contribution-calendar SVGs and contribution animations published to the `output` branch.

## Tech stack

- Markdown and HTML/CSS for the profile presentation
- Python 3 standard library for SVG generation
- SVG, GIF, JPEG, and PNG static assets
- GitHub Actions, `github-profile-3d-contrib`, `snk`, and `pacman-contribution-graph` for generated contribution visuals

## Repository structure

```text
.
├── README.md
├── assets/
│   ├── gen_hero_svg.py
│   ├── gen_hackathon_svg.py
│   ├── profile-banner.html
│   └── generated and supporting artwork
├── profile-3d-contrib/
│   └── generated contribution-calendar SVGs
└── .github/workflows/
    ├── profile-3d-contrib.yml
    └── profile-animations.yml
```

## Setup and maintenance

No package installation is required. There is no `package.json`, Python dependency file, or application server in this repository.

```bash
git clone https://github.com/adithya6845/adithya6845.git
cd adithya6845
python3 assets/gen_hero_svg.py
python3 assets/gen_hackathon_svg.py
```

The generators overwrite their corresponding SVG files in `assets/`. The workflows run on schedule or by manual dispatch from the **Actions** tab. The animation workflow also runs when the profile README or that workflow changes; it publishes generated files to the `output` branch. The 3D contribution workflow commits refreshed files to `main` when its scheduled or manually triggered run produces changes.

## Local visuals

The profile embeds artwork already tracked in this repository, including `assets/profile-banner.gif`, `assets/hackathon-wins.gif`, `assets/profile-hero.svg`, `assets/hackathon-achievements.svg`, and `assets/profile-mascot-optimized.png`.

## Status and limitations

This repository is complete as a GitHub profile presentation and asset-generation project. It does not provide a runnable web application, API, mobile application, test suite, or package lockfile. External project links in the profile point to separate repositories and are not implemented or validated here.
