"""
SECOM MES Lots API Client (Async Version)

This module provides async Python functions to interact with the SECOM Manufacturing Execution System
Lots REST API endpoints. Each function is documented with Agent_card and A2A specifications
for use by AI agents in the Solace Agent Mesh framework.

API Base URL: http://localhost:8080/api/v1
Database: MariaDB 11.2

Note: All functions are async and must be called with await.
"""

import httpx
from typing import TypedDict, List, Optional, Any, Dict


# ============================================================================
# Type Definitions (Schemas)
# ============================================================================

class ProductType(TypedDict, total=False):
    """Product Type entity schema"""
    productTypeId: int
    productCode: str
    productName: str
    productFamily: str
    targetYield: float
    specificationVersion: str
    createdAt: str  # datetime format: ISO 8601


class Equipment(TypedDict, total=False):
    """Equipment entity schema"""
    equipmentId: int
    equipmentCode: str
    equipmentName: str
    equipmentType: str
    location: str
    manufacturer: str
    installDate: str  # date format: YYYY-MM-DD
    status: str
    createdAt: str  # datetime format: ISO 8601
    updatedAt: str  # datetime format: ISO 8601


class Operator(TypedDict, total=False):
    """Operator entity schema"""
    operatorId: int
    operatorCode: str
    operatorName: str
    employeeNumber: str
    department: str
    hireDate: str  # date format: YYYY-MM-DD
    email: str
    status: str
    createdAt: str  # datetime format: ISO 8601
    updatedAt: str  # datetime format: ISO 8601


class Shift(TypedDict, total=False):
    """Shift entity schema"""
    shiftId: int
    shiftCode: str
    shiftName: str
    startTime: str  # time format: HH:MM:SS
    endTime: str  # time format: HH:MM:SS
    description: str
    createdAt: str  # datetime format: ISO 8601


class Lot(TypedDict, total=False):
    """Lot entity schema"""
    lotId: int
    lotNumber: str
    productType: ProductType
    equipment: Equipment
    operator: Operator
    shift: Shift
    productionStart: str  # datetime format: ISO 8601
    productionEnd: str  # datetime format: ISO 8601
    waferCount: int
    status: str
    createdAt: str  # datetime format: ISO 8601
    updatedAt: str  # datetime format: ISO 8601


class PageableSort(TypedDict, total=False):
    """Pageable sort information"""
    empty: bool
    sorted: bool
    unsorted: bool


class Pageable(TypedDict, total=False):
    """Pageable metadata schema"""
    pageNumber: int
    pageSize: int
    sort: PageableSort
    offset: int
    paged: bool
    unpaged: bool


class PagedLotsResponse(TypedDict, total=False):
    """Paginated lots response schema"""
    content: List[Lot]
    pageable: Pageable
    last: bool
    totalPages: int
    totalElements: int
    size: int
    number: int
    sort: PageableSort
    numberOfElements: int
    first: bool
    empty: bool


# ============================================================================
# Configuration
# ============================================================================

# Default base URL for the API
DEFAULT_BASE_URL = "http://localhost:8080/api/v1"


# ============================================================================
# Helper Functions
# ============================================================================

async def _make_request(
    method: str,
    endpoint: str,
    base_url: str = DEFAULT_BASE_URL,
    json_data: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    timeout: int = 30
) -> httpx.Response:
    """
    Internal async helper function to make HTTP requests.

    Args:
        method: HTTP method (GET, POST, PUT, DELETE)
        endpoint: API endpoint path
        base_url: Base URL of the API
        json_data: JSON payload for POST/PUT requests
        params: Query parameters
        timeout: Request timeout in seconds

    Returns:
        Response object

    Raises:
        httpx.HTTPStatusError: On request failure
    """
    url = f"{base_url}{endpoint}"

    async with httpx.AsyncClient(timeout=timeout) as client:
        response = await client.request(
            method=method,
            url=url,
            json=json_data,
            params=params,
            headers={"Content-Type": "application/json", "Accept": "application/json"}
        )
        response.raise_for_status()
        return response


# ============================================================================
# Lots API Functions
# ============================================================================

async def get_lot_by_id(lot_id: int, ) -> Lot:
    base_url: str = DEFAULT_BASE_URL
    """
    Get lot by ID.

    Returns a single lot record by lot ID from the SECOM MES database.

    Agent_card:
    -----------
    skill_id: get_lot_by_id
    skill_name: Get Lot by ID
    description: Retrieves detailed information about a specific production lot
                 using its unique lot ID. Returns complete lot information including
                 product type, equipment, operator, shift, production times, and status.
    capabilities:
      - Fetch individual lot records
      - Validate lot existence
      - Retrieve complete lot details with related entities

    A2A Spec:
    ---------
    input_schema:
      type: object
      required:
        - lot_id
      properties:
        lot_id:
          type: integer
          format: int64
          description: Unique identifier for the lot
          example: 1
        base_url:
          type: string
          description: Optional base URL for the API (default: http://localhost:8080/api/v1)
          example: "http://localhost:8080/api/v1"

    output_schema:
      type: object
      properties:
        lotId:
          type: integer
          format: int64
          description: Unique lot identifier
        lotNumber:
          type: string
          description: Lot number (e.g., LOT-202509-0001)
        productType:
          type: object
          description: Product type information
          properties:
            productTypeId:
              type: integer
              description: Product type identifier
            productCode:
              type: string
              description: Product code (e.g., LOGIC-A100)
            productName:
              type: string
              description: Product name
            productFamily:
              type: string
              description: Product family (e.g., Logic)
            targetYield:
              type: number
              format: float
              description: Target yield percentage
            specificationVersion:
              type: string
              description: Specification version
        equipment:
          type: object
          description: Equipment information
          properties:
            equipmentId:
              type: integer
              description: Equipment identifier
            equipmentCode:
              type: string
              description: Equipment code (e.g., CVD-01)
            equipmentName:
              type: string
              description: Equipment name
            equipmentType:
              type: string
              description: Equipment type (e.g., CVD, Etcher, Photolithography)
            location:
              type: string
              description: Equipment location
            manufacturer:
              type: string
              description: Equipment manufacturer
            status:
              type: string
              description: Equipment status
        operator:
          type: object
          description: Operator information
          properties:
            operatorId:
              type: integer
              description: Operator identifier
            operatorCode:
              type: string
              description: Operator code (e.g., OPR-001)
            operatorName:
              type: string
              description: Operator full name
            department:
              type: string
              description: Department name
            email:
              type: string
              description: Operator email
            status:
              type: string
              description: Operator status
        shift:
          type: object
          description: Shift information
          properties:
            shiftId:
              type: integer
              description: Shift identifier
            shiftCode:
              type: string
              description: Shift code (e.g., DAY, SWING, NIGHT)
            shiftName:
              type: string
              description: Shift name
            startTime:
              type: string
              format: time
              description: Shift start time (HH:MM:SS)
            endTime:
              type: string
              format: time
              description: Shift end time (HH:MM:SS)
        productionStart:
          type: string
          format: date-time
          description: Production start timestamp (ISO 8601)
        productionEnd:
          type: string
          format: date-time
          description: Production end timestamp (ISO 8601)
        waferCount:
          type: integer
          description: Number of wafers in the lot
        status:
          type: string
          description: Lot status (e.g., completed, in_progress)
        createdAt:
          type: string
          format: date-time
          description: Record creation timestamp
        updatedAt:
          type: string
          format: date-time
          description: Record update timestamp

    error_responses:
      - status: 404
        description: Lot not found
      - status: 500
        description: Internal server error

    Args:
        lot_id: The unique identifier of the lot
        base_url: Base URL for the API (default: http://localhost:8080/api/v1)

    Returns:
        Lot dictionary containing lot details with related entities

    Raises:
        httpx.HTTPStatusError: If the API request fails

    Example:
        >>> lot = await get_lot_by_id(1)
        >>> print(lot['lotNumber'])
        'LOT-202509-0001'
    """
    response = await _make_request("GET", f"/lots/{lot_id}", base_url=base_url)
    return response.json()


async def get_all_lots(
    page: int = 0,
    size: int = 20,
    equipment_id: Optional[int] = None,
    operator_id: Optional[int] = None,
    status: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> PagedLotsResponse:

    base_url: str = DEFAULT_BASE_URL
    """
    Get all lots with pagination and optional filters.

    Returns a paginated list of production lots in the SECOM MES database.
    Supports filtering by equipment, operator, status, and date range.

    Agent_card:
    -----------
    skill_id: get_all_lots
    skill_name: Get All Lots
    description: Retrieves a paginated list of production lots in the system with optional
                 filters for equipment, operator, status, and date range. Returns comprehensive
                 lot information including product type, equipment, operator, and shift details.
                 Supports pagination for large datasets.
    capabilities:
      - List all lots in the system with pagination
      - Filter lots by equipment ID
      - Filter lots by operator ID
      - Filter lots by status (in_progress, completed, quality_hold, released, scrapped)
      - Filter lots by production date range
      - Generate lot reports
      - Perform lot analytics
      - Export lot data
      - Navigate through large lot datasets

    A2A Spec:
    ---------
    input_schema:
      type: object
      properties:
        page:
          type: integer
          format: int32
          description: Page number (0-indexed)
          default: 0
          example: 0
        size:
          type: integer
          format: int32
          description: Number of records per page
          default: 20
          example: 20
        equipment_id:
          type: integer
          format: int32
          description: Filter by equipment ID
          example: 1
        operator_id:
          type: integer
          format: int32
          description: Filter by operator ID
          example: 1
        status:
          type: string
          description: Filter by lot status
          enum: [in_progress, completed, quality_hold, released, scrapped]
          example: "completed"
        start_date:
          type: string
          format: date-time
          description: Filter by production start date (ISO format, e.g., 2025-09-01T00:00:00)
          example: "2025-09-01T00:00:00"
        end_date:
          type: string
          format: date-time
          description: Filter by production end date (ISO format, e.g., 2025-09-30T23:59:59)
          example: "2025-09-30T23:59:59"
        base_url:
          type: string
          description: Optional base URL for the API (default: http://localhost:8080/api/v1)
          example: "http://localhost:8080/api/v1"

    output_schema:
      type: object
      properties:
        content:
          type: array
          description: Array of lot records
          items:
            type: object
            properties:
              lotId:
                type: integer
                format: int32
                description: Unique lot identifier
              lotNumber:
                type: string
                description: Lot number
              productType:
                type: object
                description: Product type information
              equipment:
                type: object
                description: Equipment information
              operator:
                type: object
                description: Operator information
              shift:
                type: object
                description: Shift information
              productionStart:
                type: string
                format: date-time
                description: Production start timestamp
              productionEnd:
                type: string
                format: date-time
                description: Production end timestamp
              waferCount:
                type: integer
                description: Number of wafers
              status:
                type: string
                description: Lot status
              createdAt:
                type: string
                format: date-time
              updatedAt:
                type: string
                format: date-time
        pageable:
          type: object
          description: Pagination metadata
          properties:
            pageNumber:
              type: integer
              description: Current page number (0-indexed)
            pageSize:
              type: integer
              description: Number of records per page
            offset:
              type: integer
              description: Record offset
        totalPages:
          type: integer
          description: Total number of pages
        totalElements:
          type: integer
          format: int64
          description: Total number of records
        size:
          type: integer
          description: Page size
        number:
          type: integer
          description: Current page number
        numberOfElements:
          type: integer
          description: Number of elements in current page
        first:
          type: boolean
          description: True if this is the first page
        last:
          type: boolean
          description: True if this is the last page
        empty:
          type: boolean
          description: True if the page has no content

    error_responses:
      - status: 500
        description: Internal server error

    Args:
        page: Page number (0-indexed, default: 0)
        size: Number of records per page (default: 20)
        equipment_id: Optional equipment ID filter
        operator_id: Optional operator ID filter
        status: Optional status filter (in_progress, completed, quality_hold, released, scrapped)
        start_date: Optional start date filter (ISO format: 2025-09-01T00:00:00)
        end_date: Optional end date filter (ISO format: 2025-09-30T23:59:59)
        base_url: Base URL for the API (default: http://localhost:8080/api/v1)

    Returns:
        PagedLotsResponse containing lots array and pagination metadata

    Raises:
        httpx.HTTPStatusError: If the API request fails

    Example:
        >>> # Get all lots (paginated)
        >>> lots_response = await get_all_lots(page=0, size=10)
        >>> print(f"Total lots: {lots_response['totalElements']}")
        Total lots: 1567

        >>> # Filter by status
        >>> completed_lots = await get_all_lots(status="completed")
        >>> print(f"Completed lots: {completed_lots['totalElements']}")

        >>> # Filter by equipment and date range
        >>> lots = await get_all_lots(
        ...     equipment_id=1,
        ...     start_date="2025-09-01T00:00:00",
        ...     end_date="2025-09-30T23:59:59"
        ... )
    """
    params: Dict[str, Any] = {"page": page, "size": size}

    if equipment_id is not None:
        params["equipmentId"] = equipment_id
    if operator_id is not None:
        params["operatorId"] = operator_id
    if status is not None:
        params["status"] = status
    if start_date is not None:
        params["startDate"] = start_date
    if end_date is not None:
        params["endDate"] = end_date

    response = await _make_request("GET", "/lots", base_url=base_url, params=params)
    return response.json()


async def get_lot_by_number(lot_number: str,) -> Lot:
    base_url: str = DEFAULT_BASE_URL
    """
    Get lot by lot number.

    Returns lot information by its unique lot number. Lot numbers are
    business identifiers used in production tracking (e.g., LOT-202509-0001).

    Agent_card:
    -----------
    skill_id: get_lot_by_number
    skill_name: Get Lot by Number
    description: Retrieves lot information using its unique lot number (business
                 identifier). Lot numbers follow the format LOT-YYYYMM-NNNN and are
                 used in daily operations for tracking production batches. Returns
                 complete lot information with all related entities.
    capabilities:
      - Look up lots by business identifier
      - Support barcode/label scanning workflows
      - Enable quick lot verification
      - Track production batches
      - Facilitate lot traceability

    A2A Spec:
    ---------
    input_schema:
      type: object
      required:
        - lot_number
      properties:
        lot_number:
          type: string
          description: Unique lot number (business identifier)
          example: "LOT-202509-0001"
          pattern: "^LOT-\\d{6}-\\d{4}$"
        base_url:
          type: string
          description: Optional base URL for the API (default: http://localhost:8080/api/v1)
          example: "http://localhost:8080/api/v1"

    output_schema:
      type: object
      properties:
        lotId:
          type: integer
          format: int64
          description: Unique lot identifier
        lotNumber:
          type: string
          description: Lot number (matches input)
        productType:
          type: object
          description: Product type information
          properties:
            productTypeId:
              type: integer
              description: Product type identifier
            productCode:
              type: string
              description: Product code (e.g., LOGIC-A100)
            productName:
              type: string
              description: Product name
            productFamily:
              type: string
              description: Product family (e.g., Logic)
            targetYield:
              type: number
              format: float
              description: Target yield percentage
            specificationVersion:
              type: string
              description: Specification version
        equipment:
          type: object
          description: Equipment information
          properties:
            equipmentId:
              type: integer
              description: Equipment identifier
            equipmentCode:
              type: string
              description: Equipment code
            equipmentName:
              type: string
              description: Equipment name
            equipmentType:
              type: string
              description: Equipment type
            location:
              type: string
              description: Equipment location
            manufacturer:
              type: string
              description: Equipment manufacturer
            status:
              type: string
              description: Equipment status
        operator:
          type: object
          description: Operator information
          properties:
            operatorId:
              type: integer
              description: Operator identifier
            operatorCode:
              type: string
              description: Operator code
            operatorName:
              type: string
              description: Operator full name
            department:
              type: string
              description: Department name
            email:
              type: string
              description: Operator email
            status:
              type: string
              description: Operator status
        shift:
          type: object
          description: Shift information
          properties:
            shiftId:
              type: integer
              description: Shift identifier
            shiftCode:
              type: string
              description: Shift code (DAY, SWING, NIGHT)
            shiftName:
              type: string
              description: Shift name
            startTime:
              type: string
              format: time
              description: Shift start time
            endTime:
              type: string
              format: time
              description: Shift end time
        productionStart:
          type: string
          format: date-time
          description: Production start timestamp (ISO 8601)
        productionEnd:
          type: string
          format: date-time
          description: Production end timestamp (ISO 8601)
        waferCount:
          type: integer
          description: Number of wafers in the lot
        status:
          type: string
          description: Lot status (e.g., completed, in_progress)
        createdAt:
          type: string
          format: date-time
          description: Record creation timestamp
        updatedAt:
          type: string
          format: date-time
          description: Record update timestamp

    error_responses:
      - status: 404
        description: Lot with specified number not found
      - status: 500
        description: Internal server error

    Args:
        lot_number: The unique lot number (e.g., "LOT-202509-0001")
        base_url: Base URL for the API (default: http://localhost:8080/api/v1)

    Returns:
        Lot dictionary containing lot details

    Raises:
        httpx.HTTPStatusError: If the API request fails

    Example:
        >>> lot = await get_lot_by_number("LOT-202509-0001")
        >>> print(f"{lot['lotNumber']} - {lot['status']} - {lot['waferCount']} wafers")
        LOT-202509-0001 - completed - 24 wafers
    """
    response = await _make_request("GET", f"/lots/number/{lot_number}", base_url=base_url)
    return response.json()


# ============================================================================
# Utility Functions for AI Agents
# ============================================================================

async def safe_get_lot(lot_id: int, ) -> Optional[Lot]:
    base_url: str = DEFAULT_BASE_URL
    """
    Safely get lot by ID with error handling.

    Returns None if lot not found instead of raising an exception.
    Useful for AI agents that need graceful error handling.

    Args:
        lot_id: The unique identifier of the lot
        base_url: Base URL for the API

    Returns:
        Lot dictionary or None if not found or on error

    Example:
        >>> lot = await safe_get_lot(999999)
        >>> if lot is None:
        ...     print("Lot not found")
    """
    try:
        return await get_lot_by_id(lot_id, base_url)
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            return None
        raise
    except httpx.HTTPError:
        return None


async def safe_get_lot_by_number(lot_number: str, base_url: str = DEFAULT_BASE_URL) -> Optional[Lot]:
    """
    Safely get lot by number with error handling.

    Returns None if lot not found instead of raising an exception.
    Useful for AI agents that need graceful error handling.

    Args:
        lot_number: The unique lot number
        base_url: Base URL for the API

    Returns:
        Lot dictionary or None if not found or on error

    Example:
        >>> lot = await safe_get_lot_by_number("LOT-999999-9999")
        >>> if lot is None:
        ...     print("Lot not found")
    """
    try:
        return await get_lot_by_number(lot_number, base_url)
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            return None
        raise
    except httpx.HTTPError:
        return None


# ============================================================================
# Module Exports
# ============================================================================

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

    # Core API functions (matching OpenAPI spec)
    'get_lot_by_id',
    'get_all_lots',
    'get_lot_by_number',

    # Utility functions
    'safe_get_lot',
    'safe_get_lot_by_number',

    # Configuration
    'DEFAULT_BASE_URL',
]
