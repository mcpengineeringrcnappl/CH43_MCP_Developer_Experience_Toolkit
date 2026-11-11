"""Chapter 43 domain computation; owned by this backend."""
import hashlib
import ipaddress
import json
import re
import statistics
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urlsplit
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import Draft202012Validator

def result(summary, facts, allowed=True, patch=None):
    return {'allowed': bool(allowed), 'summary': summary, 'facts': facts, 'proposed_patch': patch or {}}

def evaluate(record, parameters):
    manifest = record['data']['manifest']
    schema = {'type': 'object', 'required': ['name', 'owner', 'capabilities'], 'properties': {'name': {'type': 'string', 'minLength': 3}, 'owner': {'type': 'string', 'minLength': 3}, 'capabilities': {'type': 'array', 'minItems': 1}}, 'additionalProperties': False}
    findings = [error.message for error in Draft202012Validator(schema).iter_errors(manifest)]
    return result('Capstone specification manifest and acceptance-plan structure validated; no project deployment generated.', {'manifest': manifest, 'findings': findings, 'test_plan': ['schema', 'tenant isolation', 'approval', 'timeouts', 'evidence'], 'deliverable': 'reviewed specification and acceptance evidence', 'production_code_generation': False}, not findings, {'specification_review': 'accepted'})
