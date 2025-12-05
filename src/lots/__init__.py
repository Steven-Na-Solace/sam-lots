"""
SECOM MES Lots API Client

This package provides async API functions for interacting with the SECOM MES
Lots REST API endpoints within the Solace Agent Mesh framework.
"""

from .lots_api import (
    # Type definitions
    Lot,
    ProductType,
    Equipment,
    Operator,
    Shift,
    Pageable,
    PageableSort,
    PagedLotsResponse,

    # Core API functions (matching OpenAPI spec)
    get_lot_by_id,
    get_all_lots,
    get_lot_by_number,

    # Utility functions
    safe_get_lot,
    safe_get_lot_by_number,

    # Configuration
    DEFAULT_BASE_URL,
)

__version__ = "1.0.0"

__all__ = [
    # Type definitions
    'Lot',
    'ProductType',
    'Equipment',
    'Operator',
    'Shift',
    'Pageable',
    'PageableSort',
    'PagedLotsResponse',

    # Core API functions
    'get_lot_by_id',
    'get_all_lots',
    'get_lot_by_number',

    # Utility functions
    'safe_get_lot',
    'safe_get_lot_by_number',

    # Configuration
    'DEFAULT_BASE_URL',
]
