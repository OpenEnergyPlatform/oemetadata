# SPDX-FileCopyrightText: 2026 Ludwig Hülk <@Ludee> © Reiner Lemoine Institut
# SPDX-FileCopyrightText: oemetadata <https://github.com/OpenEnergyPlatform/oemetadata/>
# SPDX-License-Identifier: MIT

"""Build the JSON-LD documents for the example graphs.

Shared by build_source/scripts/create_graph.py and the tests, so both
create exactly the same document.
"""

import copy
from urllib.parse import quote


def combine(example: dict, context: dict) -> dict:
    """Replace the remote @context of the example with the local context."""
    return {
        "@context": context["@context"],
        **{key: value for key, value in example.items() if key != "@context"},
    }


def identify(document: dict) -> dict:
    """Give the main nodes of the graph IRIs derived from the dataset `path`.

    The context maps `path` to `@id`, so dataset and resources are already
    identified by their `path`. A relative resource `path` (e.g. `example.csv`)
    is resolved below the dataset by setting `@base` to the dataset IRI.

    The context cannot name the remaining nodes, because JSON-LD cannot build
    an IRI from two values. This function adds:

    * metadata record: `<dataset>#metadata`
    * contributions: `<dataset>#contributor-1`, `#contributor-2`, ...
    * table schema: `<resource>#table-schema`
    * fields: `<resource>#<field name>`

    `table-schema` contains a hyphen, which is not allowed in field names,
    so it cannot collide with a field fragment.

    Without an absolute dataset `path`, the document stays unchanged.
    """
    document = copy.deepcopy(document)
    dataset_iri = document.get("path") or ""
    if not dataset_iri.startswith(("http://", "https://")):
        return document

    document["@context"] = {
        **document["@context"],
        "@base": dataset_iri.rstrip("/") + "/",
    }

    if isinstance(document.get("metaMetadata"), dict):
        document["metaMetadata"]["@id"] = f"{dataset_iri}#metadata"

    for number, contributor in enumerate(document.get("contributors") or [], start=1):
        contributor["@id"] = f"{dataset_iri}#contributor-{number}"

    for resource in document.get("resources", []):
        resource_path = resource.get("path")
        schema = resource.get("schema")
        if not resource_path or not isinstance(schema, dict):
            continue
        schema["@id"] = f"{resource_path}#table-schema"
        for field in schema.get("fields", []):
            if field.get("name"):
                field["@id"] = f"{resource_path}#{quote(field['name'], safe='')}"
    return document


def build(example: dict, context: dict) -> dict:
    """Create the JSON-LD document for an example."""
    return identify(combine(example, context))
