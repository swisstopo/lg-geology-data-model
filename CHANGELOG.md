# Changelog

## [4.7.0] - 2026-12-15
### Added
- New Bedrock and Unconsolidated Deposits list values for the new mapsheets (see `SCHEMA_CHANGES.yaml`)
- Translation coverage summary printed by `gcdocs generate` and shown in the CI run

### Changed
- `rock_spe` values copied to `runc_geol_mapping_unit` (`Unconsolidated_Deposits_PT`)
- New cover image, with relief now taken from `wms.geo.admin.ch`

### Fixed
- `gcdocs generate` stops if the translation workbook `_GeolCodeText_Trad.xlsx` is missing
- ER diagram shows all fields instead of the first 20
- German names `Bundesamt für Landestopografie` and `Landesgeologie`

## [4.6.2] - 2026-12-14
### Fixed
- Typo on cover pages

## [4.6.1] - 2026-11-17
### Added
- R19 mapsheets
- IT and EN PDFs in the release artefacts

### Changed
- `.docx` files removed from the release artefacts

### Fixed
- Missing `abor_fm_b` attribute (boreholes)
- FontAwesome upgrade for the PDF build

## [4.6.0] - 2026-09-15
### Fixed
- Documenting `gcover schema`  tables and schema extraction

## [4.5.0] - 2026-07-02
### Fixed
- Don't use `_I_Sbutypes`
- Auto-generate help sections and doc

## [4.4.1] - 2026-04-14
### Fixed
- Missing coded domains
- Release all artefacts

## [4.4.0] - 2026-04-14
### Added
- Generation of the ER diagram


## [4.3.3] - 2026-04-09
### Added
- Improved `Geology Mapping Tools` (mapping code between input data and this model)
- Improved minor version management on AWS S3
- Added the `HOWTO_REALEASE.md`

## [4.3.2] - 2026-04-04
### Fixed
- Deprecated GitHub Action runners
### Added
- CD Bund header for PDF documents (model, schema diff, release notes)
- Tracking changes in `CHANGELOG.md`, `SCHEMA_VERSION.yaml` and `DATA_RELEASE.yaml`
- Release on merge to `master`
- generate the model schema diff doc and reports (incorporated into artefacts)


## [4.3.1] - 2026-03-25
### Fixed
- Double column rendering in German PDF output (#181)
### Added
- Italian and English translations (attributes and code)

## [4.3.0] - 2026-02-16
### Added
- PDF custom metadata (Model Revision, Git Hash, Language)
- CLI to export all coded domains from SDE JSON
- Creating a new `gcodcs` python module

## [4.2.0] - 2025-11-27
### Added
- Italian and English language scaffolding (draft)
- Replacing `babel` by a simple translation class

## [4.1.0] - 2025-07-30
### Added
- Kartiereinheiten (KE) as domain source for Bedrock
- PDF metadata validation via exiftool

## [4.0.0] - 2024-11-25
### First published automated publish version of de datamodel and model changes from SDE export
