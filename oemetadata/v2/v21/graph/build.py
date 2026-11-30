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
    """Give resources and fields IRIs below the IRI of the dataset.

    The context maps `path` to `@id`. The dataset `path` is an absolute
    IRI, the resource `path` is usually relative (e.g. `example.csv`).
    Setting `@base` to the dataset IRI resolves it below the dataset:
    `…/oemetadata_table_template/example.csv`.

    Fields get the resource `path` plus the field name as fragment, which
    JSON-LD resolves the same way: `…/example.csv#year`. The context cannot
    do this itself, because JSON-LD cannot build an IRI from two values.

    Without an absolute dataset `path`, everything stays as it is.
    """
    document = copy.deepcopy(document)
    dataset_iri = document.get("path") or ""
    if not dataset_iri.startswith(("http://", "https://")):
        return document

    document["@context"] = {
        **document["@context"],
        "@base": dataset_iri.rstrip("/") + "/",
    }

    for resource in document.get("resources", []):
        resource_path = resource.get("path")
        if not resource_path:
            continue
        for field in resource.get("schema", {}).get("fields", []):
            if field.get("name"):
                field["@id"] = f"{resource_path}#{quote(field['name'], safe='')}"
    return document


def build(example: dict, context: dict) -> dict:
    """Create the JSON-LD document for an example."""
    return identify(combine(example, context))
