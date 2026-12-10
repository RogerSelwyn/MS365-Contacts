# pylint: disable=unused-import

"""Tests for MS365 Contacts."""

from custom_components.ms365_contacts.classes import api  # noqa: F401
from custom_components.ms365_contacts.diagnostics import async_get_config_entry_diagnostics  # noqa: F401
from custom_components.ms365_contacts.helpers.config_entry import MS365ConfigEntry  # noqa: F401
from custom_components.ms365_contacts.helpers.utils import get_tenant_id  # noqa: F401

INTEGRATION = "custom_components.ms365_contacts"
