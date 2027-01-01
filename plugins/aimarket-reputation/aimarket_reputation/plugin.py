"""reputation plugin for AIMarket Hub."""

from aimarket_hub.plugin import HubPlugin
from aimarket_reputation.reputation_oracle import *


class ReputationPlugin(HubPlugin):
    name = "aimarket-reputation"
    version = "2.0.2"
    description = "Library: an in-memory model of bonds, signed outcomes and disputes; adds nothing to the hub"
    homepage = "https://github.com/alexar76/aimarket-plugins"
    category = "reputation"

    def register_routes(self, router):
        # The reputation HTTP API (/reputation/events, /reputation/slashes, /reputation/disputes,
        # /reputation/{hub_url}) is served by the hub core. This plugin is a thin re-export shim
        # of aimarket_hub.reputation_oracle and registers no routes of its own.
        return

    def on_startup(self, db):
        self._oracle = None
