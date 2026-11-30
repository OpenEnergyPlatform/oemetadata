<!--
SPDX-FileCopyrightText: 2019 Ludwig Hülk <@Ludee> © Reiner Lemoine Institut
SPDX-FileCopyrightText: 2019 Jonas Huber <jh-RLI> © Reiner Lemoine Institut
SPDX-FileCopyrightText: 2019 Christian Hofmann <christian-rli> © Reiner Lemoine Institut
SPDX-FileCopyrightText: oemetadata <https://github.com/OpenEnergyPlatform/oemetadata/>
SPDX-License-Identifier: MIT
-->

# Changelog

All notable changes to this project will be documented in this file. <br>
For each version, important additions, changes and removals are listed here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Start new version 2.1. [(#)](https://github.com/OpenEnergyPlatform/oemetadata/pull/)
- Add badges for Zenodo publication, FAIRsharing DOI and RDA MSC [(#273)](https://github.com/OpenEnergyPlatform/oemetadata/pull/273)
- Dataset creator to contributors [(#304)](https://github.com/OpenEnergyPlatform/oemetadata/pull/304)
- Add `mappingRelation` to `isAbout` [(#307)](https://github.com/OpenEnergyPlatform/oemetadata/pull/307)
- Add `mappingRelation` to `valueReference` [(#307)](https://github.com/OpenEnergyPlatform/oemetadata/pull/307)
- Tests for example and template to be valid frictionless datapackage [(#305)](https://github.com/OpenEnergyPlatform/oemetadata/pull/305)
- Add spatial information to dataset [(#310)](https://github.com/OpenEnergyPlatform/oemetadata/pull/310)
- Add temporal information to dataset [(#310)](https://github.com/OpenEnergyPlatform/oemetadata/pull/310)
- Add a module `Energy Systems` for dataset [(#312)](https://github.com/OpenEnergyPlatform/oemetadata/pull/312)
- Add a module `Measurement Data` for dataset [(#313)](https://github.com/OpenEnergyPlatform/oemetadata/pull/313)
- Add a module `Data Transformation Software` for dataset [(#314)](https://github.com/OpenEnergyPlatform/oemetadata/pull/314)
- Add script to generate graph in ttl [(#319)](https://github.com/OpenEnergyPlatform/oemetadata/pull/319)
- Add tests for datapackage [(#326)](https://github.com/OpenEnergyPlatform/oemetadata/pull/326)
- Add context definition for isAbout [(#329)](https://github.com/OpenEnergyPlatform/oemetadata/pull/329)
- Add documentation for mappingRelation property in the schema [(#329)](https://github.com/OpenEnergyPlatform/oemetadata/pull/329)
- Script to create JSON-LD graphs and tests for the graphs [(#330)](https://github.com/OpenEnergyPlatform/oemetadata/pull/330)

### Changed
- Update TLDR URL in example sourceLicenses [(#275)](https://github.com/OpenEnergyPlatform/oemetadata/pull/275)
- Scripts in build_source produce same json as provided in repo [(#284)](https://github.com/OpenEnergyPlatform/oemetadata/pull/284)
- Update python env instructions to latest version [(#284)](https://github.com/OpenEnergyPlatform/oemetadata/pull/284)
- Update datapackage logo link [(#311)](https://github.com/OpenEnergyPlatform/oemetadata/pull/311)
- Update `create_example.py` and add `example_modules.json` [(#312)](https://github.com/OpenEnergyPlatform/oemetadata/pull/312)
- Update spatial context keys [(#321)](https://github.com/OpenEnergyPlatform/oemetadata/pull/321)
- Update `@id` fields to `id` [(#322)](https://github.com/OpenEnergyPlatform/oemetadata/pull/322)
- Update requirements and versions in the codecov workflow [(#324)](https://github.com/OpenEnergyPlatform/oemetadata/pull/324)
- Update existing test cases [(#326)](https://github.com/OpenEnergyPlatform/oemetadata/pull/326)
- Update semantics of isAbout using RDF reification [(#329)](https://github.com/OpenEnergyPlatform/oemetadata/pull/329)
- Update, improve and sort `context.json` [(#330)](https://github.com/OpenEnergyPlatform/oemetadata/pull/330)
- Rename `@id` and `id` to `iri` [(#330)](https://github.com/OpenEnergyPlatform/oemetadata/pull/330)

### Removed


## [2.0.4] - Patch Release - Patch Dataset Id - 2025-03-11

### Added
- Introduce scoped context for spatial and temporal objects [(#260)](https://github.com/OpenEnergyPlatform/oemetadata/pull/260)
- Add script to manage latest folder [(#264)](https://github.com/OpenEnergyPlatform/oemetadata/pull/264)

### Changed
- Fix bugs in JSON-LD context [(#260)](https://github.com/OpenEnergyPlatform/oemetadata/pull/260)
- Fix version number in bumpversion [(#264)](https://github.com/OpenEnergyPlatform/oemetadata/pull/264)
- Update dataset `id` to `@id` [(#267)](https://github.com/OpenEnergyPlatform/oemetadata/pull/267)

### Removed
- Remove build_source folder from latest [(#264)](https://github.com/OpenEnergyPlatform/oemetadata/pull/264)


## [2.0.3] - Patch Release - Patch Install and Repo - 2025-02-17

### Added
- Add missing init files [(#254)](https://github.com/OpenEnergyPlatform/oemetadata/pull/254)
- Add new user [(#255)](https://github.com/OpenEnergyPlatform/oemetadata/pull/255)
- Add pyproject.toml [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Add SECURITY.md [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Add .pre-commit-config.yaml [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Add .bumpversion.toml [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)

### Changed
- Update procedures and documentation [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Rename tests folder to test [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Update workflows [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Rename metadata folder to oemetadata [(#261)](https://github.com/OpenEnergyPlatform/oemetadata/pull/261)

### Removed
- Delete setup.py [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)
- Delete unused configs [(#256)](https://github.com/OpenEnergyPlatform/oemetadata/pull/256)


## [2.0.2] - Patch Release - Add RDF terms - 2025-01-22

### Added
- Add REUSE Software compliance check [(#218)](https://github.com/OpenEnergyPlatform/oemetadata/pull/218)
- Add example fields function [(#220)](https://github.com/OpenEnergyPlatform/oemetadata/pull/220)
- Add year to copyright info [(#236)](https://github.com/OpenEnergyPlatform/oemetadata/pull/236)
- Add test for `@context` with the example.json as valid JSON-LD [(#234)](https://github.com/OpenEnergyPlatform/oemetadata/pull/234)

### Changed
- Update documentation and README [(#209)](https://github.com/OpenEnergyPlatform/oemetadata/pull/209)
- Move old metadata versions to folder [(#209)](https://github.com/OpenEnergyPlatform/oemetadata/pull/209)
- Update JSON schema from (draft-07) to (Draft 2020-12) [(#212)](https://github.com/OpenEnergyPlatform/oemetadata/pull/212)
- Update all tests [(#212)](https://github.com/OpenEnergyPlatform/oemetadata/pull/212)
- Separate `timeseries - resolution` into `resolutionValue` and `resolutionUnit` [(#213)](https://github.com/OpenEnergyPlatform/oemetadata/pull/213)
- Rename URI from `path` to `@id` [(#214)](https://github.com/OpenEnergyPlatform/oemetadata/pull/214)
- Rename ``source``- ``licenses`` to ``sourceLicenses`` [(#215)](https://github.com/OpenEnergyPlatform/oemetadata/pull/215)
- Update create template [(#217)](https://github.com/OpenEnergyPlatform/oemetadata/pull/217)
- Update folder structure [(#221)](https://github.com/OpenEnergyPlatform/oemetadata/pull/221)
- Update python version to 3.12 [(#223)](https://github.com/OpenEnergyPlatform/oemetadata/pull/223)
- Update REUSE licenses for json [(#225)](https://github.com/OpenEnergyPlatform/oemetadata/pull/225)
- Update example contributors and roles [(#225)](https://github.com/OpenEnergyPlatform/oemetadata/pull/225)
- Update keyword titles [(#239)](https://github.com/OpenEnergyPlatform/oemetadata/pull/239)
- Update the json-ld context to cover 100% of oemetadata´s properties and provide RDF, this PR also includes a new test that validates the `@context` together with the example.json as valid json ld [(#234)](https://github.com/OpenEnergyPlatform/oemetadata/pull/234)
- Update documentation with logos and cardinality [(#242)](https://github.com/OpenEnergyPlatform/oemetadata/pull/242)
- Update documentation with versioning [(#243)](https://github.com/OpenEnergyPlatform/oemetadata/pull/243)
- Move the `@context` to dataset level [(#246)](https://github.com/OpenEnergyPlatform/oemetadata/pull/246)
- Update the context.json and add terms for all keys [(#234)](https://github.com/OpenEnergyPlatform/oemetadata/pull/234)

### Removed
- Remove LinkedData section [(#246)](https://github.com/OpenEnergyPlatform/oemetadata/pull/246)
- Remove requirements_docs.txt [(#247)](https://github.com/OpenEnergyPlatform/oemetadata/pull/247)


## [2.0.1] - Patch Release - Fix Branches - 2024-10-31

### Changed
- HotFix naming errors in some files related to the renaming of master to production [#202](https://github.com/OpenEnergyPlatform/oemetadata/issues/202)


## [2.0.0] - Major Release - Refactor OEMetadata for NFDI - 2024-10-31

### Added
- Add OEMetadata version 2.0: [(#144)](https://github.com/OpenEnergyPlatform/oemetadata/issues/144)
- Introduce a schema build system: [(#105)](https://github.com/OpenEnergyPlatform/oemetadata/pull/105)
  - The build files (schema & script) are maintained for each version (starting form v1.6.0) within the new directory called "metadata/(version)/build_source"  
  - The schema is rather long and complex. We split the long schema.json into modules. The modules are assembled in a json file that specifies the structure of the final schema.json, and it is called schema_structure.json.
  - It uses JSON schema $ref elements to reference the schema modules, and it provides code to resolve the reference´s and generate the complete schema.json.
- Add code to generate an example.json based on the schema.json [(#105)](https://github.com/OpenEnergyPlatform/oemetadata/pull/105)
- Add updated context.json [(#154)](https://github.com/OpenEnergyPlatform/oemetadata/pull/154)
- Add ``embargoPeriod`` section with keys ``start``, ``end``, ``isActive`` [(#155)](https://github.com/OpenEnergyPlatform/oemetadata/pull/155)
- Add ``path`` to ``contributors`` [(#157)](https://github.com/OpenEnergyPlatform/oemetadata/pull/157)
- Add organization to contributors [(#157)](https://github.com/OpenEnergyPlatform/oemetadata/pull/157)
- Add roles to contributors [(#157)](https://github.com/OpenEnergyPlatform/oemetadata/pull/157)
- Add section for ``Linked Data`` keys [(#159)](https://github.com/OpenEnergyPlatform/oemetadata/pull/159)
- Add mandatory fields to the json schema (Iron Badge) [(#160)](https://github.com/OpenEnergyPlatform/oemetadata/pull/160)
- Add key ``copyrightStatement`` to ``sources`` [(#162)](https://github.com/OpenEnergyPlatform/oemetadata/pull/162)
- Add key nullable to fields section (columns) [(#161)](https://github.com/OpenEnergyPlatform/oemetadata/pull/161)
- Add explicit json types [(#166)](https://github.com/OpenEnergyPlatform/oemetadata/pull/166)
- Add key ``topics`` to ``general`` [(#170)](https://github.com/OpenEnergyPlatform/oemetadata/pull/170)
- Add badge labels to documentation [(#175)](https://github.com/OpenEnergyPlatform/oemetadata/pull/175)
- Implement schema build system v1: Enhance the resolve and generation module [(#180)](https://github.com/OpenEnergyPlatform/oemetadata/pull/180)
- Add basic documentation with MkDocs [(#184)](https://github.com/OpenEnergyPlatform/oemetadata/pull/184)
- Add key ``publisher`` to ``context`` [(#191)](https://github.com/OpenEnergyPlatform/oemetadata/pull/191)
- Add array ``authors`` to ``sources``. [(#193)](https://github.com/OpenEnergyPlatform/oemetadata/pull/193)
- Add ``year`` to ``sources`` [(#194)](https://github.com/OpenEnergyPlatform/oemetadata/pull/194)
- Add key ``description`` to ``collection`` and update badges [(#195)](https://github.com/OpenEnergyPlatform/oemetadata/pull/195)
- Add mappings to DCAT-AP to the documentation [(#198)](https://github.com/OpenEnergyPlatform/oemetadata/pull/198)
- Add issue template for user kudos [(#199)](https://github.com/OpenEnergyPlatform/oemetadata/pull/199)

### Changed
- Remove comment field as it holds information on how to fill out the metadata and therefore should not be part of the actual oemetadata but the documentation. [#105](https://github.com/OpenEnergyPlatform/oemetadata/pull/105)
- Update the schema json file content (schema generation still broken, add desired output) and fix the schema path in the script for generating examples (it pointed to an incorrect directory and file name) [(#149)](https://github.com/OpenEnergyPlatform/oemetadata/pull/149)
- Update broken Link in key description example [(#159)](https://github.com/OpenEnergyPlatform/oemetadata/pull/159)
- Update ``resource/profile`` to ``resource/type`` [(#164)](https://github.com/OpenEnergyPlatform/oemetadata/pull/164)
- Update links in context.json and example.json for all versions [(#167)](https://github.com/OpenEnergyPlatform/oemetadata/pull/167)
- Restrict the version number to only major and minor versions since 2.0 [(#168)](https://github.com/OpenEnergyPlatform/oemetadata/pull/168)
- Update all descriptions and examples [(#175)](https://github.com/OpenEnergyPlatform/oemetadata/pull/175)
- Build scripts use a settings file to share variables [(#177)](https://github.com/OpenEnergyPlatform/oemetadata/pull/177)
- Refactor the ``spatial`` section and add new keys for location: ``address``, ``@id``, ``latitude``, ``longitude`` and for extent: ``name``, ``@id``, ``resolutionValue``, ``resolutionUnit``, ``boundingBox``, ``crs`` [(#179)](https://github.com/OpenEnergyPlatform/oemetadata/pull/179)
- Move ``linkedData`` keys to the top of the resource [(#183)](https://github.com/OpenEnergyPlatform/oemetadata/pull/183)
- Update order of keys in section context [(#191)](https://github.com/OpenEnergyPlatform/oemetadata/pull/191)

### Removed
- Remove email from contributors [(#157)](https://github.com/OpenEnergyPlatform/oemetadata/pull/157)
- Remove all additionalProperties is false [(#163)](https://github.com/OpenEnergyPlatform/oemetadata/pull/163)
- Remove duplicate keys from resources [(#165)](https://github.com/OpenEnergyPlatform/oemetadata/pull/165)
- Remove linkedData section and keys [(#176)](https://github.com/OpenEnergyPlatform/oemetadata/pull/176)


## [1.6.0] - Release - Introduce badges in json schema - 2023-05-30

### Added
- Add badge for all fields [PR#117](https://github.com/OpenEnergyPlatform/oemetadata/pull/117)
- Add CITATION.cff with list of authors [(#111)](https://github.com/OpenEnergyPlatform/oemetadata/pull/111)

### Changed
- Separate examples from description and put into its own key-value pair [(PR#117)](https://github.com/OpenEnergyPlatform/oemetadata/pull/117)
- Add issue and PR templates [(#116)](https://github.com/OpenEnergyPlatform/oemetadata/pull/116)
- Update context field [(PR#114)](https://github.com/OpenEnergyPlatform/oemetadata/pull/114)


## [1.5.2] - Release - Fix Repo and Package - 2022-11-18

### Added
- Add WORKFLOWS to automate package build and upload process on test and production PyPI

### Changed
- Fix missing json files in pypi oemetadata package
- Update context.json to ensure ontologically annotated metadata can be sparkled #99


## [1.5.1] - Release - Ontology-Ready - 2022-02-21

### Added
- Use  [GitHub projects](https://github.com/OpenEnergyPlatform/oemetadata/projects) to organise releases
- Add new example table to show connection to OEO
- Add test for latest directory to CI [PR#74]
- Add tests for v151 [PR#81]
- Add release version directory for oem-v151

### Changed
- Update ``subject`` to work with OEO
- Rename and update ``isAbout`` to work with OEO
- Rename and update ``valueReference`` to work with OEO
- Improve documentation
- Update schema.json
- Update CHANGELOG.md and give names to releases
- Update CONTRIBUTING.md


## [1.5.0] - Release - Get Some Semantics - 2021-11-18

### Added
- Add keys for linked data compatibility: ``@context``, ``@id``, ``subject``, ``is_about``, ``value_reference``
- Add context.json file
- Add licence information to README.md

### Changed
- Clarify instructions for dealing with non-applicable keys (null) and missing values ("todo")
- Make key 13.2 ``timeseries`` a list
- Relocate development information from README.md to CONTRIBUTING.md
- Update all .json files to v1.5.0
- Reintroduce automated tests (CI) by switching form travis-ci to GitHub actions [#63]
- Updated schema.json for v1.5.0 now includes the new key ``title`` which describes the title of the current field [#56] adapted from [PR#43]

### Removed
- Delete future directory


## [1.4.1] Minor Release - Repo Upgrade - 2021-01-18

### Added
- Add directory for v1.4.1
- Add tests for v1.4.1
- Add current section to Changelog, documenting all changes in current branch and stage for release
- Extend black options, COMMAND tox -v now shows exactly what code must be reformatted

### Changed
- Rename repository from "metadata" to "oemetadata"


## [1.4.0] Release - It'll be a standard - 2021-01-11

### Added
- Add ``timeseries`` to ``temporal``
- Add ``context`` object for project information
- Add ``object`` to ``contributors`` to decide between data and metadata
- Add ``profile`` to ``resources`` according to datapackage standard
- Add ``encoding`` to ``resources`` according to datapackage standard
- Add ``schema`` to ``resources`` according to datapackage standard
- Add ``type`` to ``fields`` for data types
- Add ``primaryKey``
- Add ``foreignKeys``
- Add ``dialect``
- Add ``review``
- Add ``metaMetadata``
- Add ``_comment``

### Changed
- Rename ``url`` to ``path`` according to datapackage standard


## [1.0.1] Initial Release - Hello OEMetadata - 2019-11-07

### Added
- OEMetadata version v1.3.0 metadata schema, example, template
- OEMetadata version v1.4.0 metadata schema, example, template
- Python implementation and tests for schema, example, template of v1.3.0
- Python implementation and tests for schema, example, template of v1.4.0
- Implementation of metaschema (draft07) and test of metaschema
