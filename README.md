# KI Unit 100 - Insula App Catalog

Public repository for the KI Unit 100 Insula catalog.

## Release process

The production workflow reconstructs the prepared release archive, builds and pushes the seven custom OCI images, replaces all BUILD_REQUIRED / REPLACE_OWNER placeholders with immutable sha256 image references, validates exactly 100 manifests, and only then deploys the static catalog to GitHub Pages.

The legacy 304-app ChatGPT Site is intentionally not modified by this repository.

Release candidate archive SHA-256:
`941639438fb1e1f1f7b338e3c6f32338dd96da3671f53ad2c84e056425112a6f`

The GitHub Pages deployment is considered successful only after the workflow reports 100/100 manifests and zero unresolved image placeholders.
