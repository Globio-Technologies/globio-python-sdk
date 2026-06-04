"""Globio SDK type definitions.

All data models used across the SDK are defined here as dataclasses,
mirroring the TypeScript interfaces in the JS SDK.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Generic, List, Literal, Optional, TypeVar

from globio.exceptions import GlobioError

T = TypeVar("T")


# ---------------------------------------------------------------------------
# Core / Base types
# ---------------------------------------------------------------------------


@dataclass
class GlobioConfig:
    """Client configuration.

    Attributes:
        api_key: Project API key.
        base_url: Base URL for the Globio API.
        environment: Deployment environment name.
    """

    api_key: str
    base_url: str = "https://api.globio.stanlink.online"
    environment: str = "production"


@dataclass
class GlobioSession:
    """Authenticated session data returned after sign-in.

    Attributes:
        user_id: The authenticated user's ID.
        access_token: Short-lived JWT access token.
        refresh_token: Long-lived token used to obtain new access tokens.
        expires_at: Unix timestamp (seconds) when the access token expires.
    """

    user_id: str
    access_token: str
    refresh_token: str
    expires_at: int


@dataclass
class GlobioUser:
    """Globio user profile.

    Attributes:
        id: Unique user identifier.
        email: User's email address, if available.
        display_name: User's display name, if set.
        avatar_url: URL to the user's avatar image, if set.
        role: User's role string.
        email_verified: Whether the user's email is verified.
        metadata: Arbitrary key-value metadata attached to the user.
        created_at: Unix timestamp (seconds) when the user was created.
    """

    id: str
    role: str
    email_verified: bool
    created_at: int
    email: Optional[str] = None
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class GlobioResult(Generic[T]):
    """Wrapper for API responses, similar to a Result/Either monad.

    Attributes:
        success: Whether the request succeeded.
        data: The response payload on success.
        error: The error details on failure.
    """

    success: bool
    data: Optional[T] = None
    error: Optional[GlobioError] = None


# ---------------------------------------------------------------------------
# Document / Database types
# ---------------------------------------------------------------------------

QueryOperator = Literal["==", "!=", ">", "<", ">=", "<=", "array-contains"]
OrderDirection = Literal["asc", "desc"]


@dataclass
class DocumentQueryOptions:
    """Options for querying document collections.

    Attributes:
        where: List of filter conditions.
        order_by: Ordering specification as ``{"field": str, "direction": "asc"|"desc"}``.
        limit: Maximum number of documents to return.
        start_after: Cursor for pagination.
    """

    where: Optional[List[Dict[str, Any]]] = None
    order_by: Optional[Dict[str, str]] = None
    limit: Optional[int] = None
    start_after: Optional[str] = None


@dataclass
class GlobioDocument(Generic[T]):
    """A versioned document stored in a Globio collection.

    Attributes:
        id: Document identifier.
        version: Document version number.
        created_at: Unix timestamp (seconds) when the document was created.
        updated_at: Unix timestamp (seconds) when the document was last updated.
        data: The document payload.
    """

    id: str
    version: int
    created_at: int
    updated_at: int
    data: T


@dataclass
class DocCollection:
    """Metadata for a document collection.

    Attributes:
        id: Collection identifier.
        project_id: Owning project ID.
        name: Collection name.
        parent_collection_id: Parent collection ID for subcollections.
        parent_document_id: Parent document ID for subcollections.
        schema: JSON schema string for validation.
        rules: Security rules string.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    schema: str
    rules: str
    created_at: int
    parent_collection_id: Optional[str] = None
    parent_document_id: Optional[str] = None


@dataclass
class DocIndex:
    """Index definition for a document collection.

    Attributes:
        id: Index identifier.
        collection_id: Collection this index belongs to.
        project_id: Owning project ID.
        field_path: Dot-separated field path being indexed.
        index_type: Type of index ordering.
        composite: Whether this is part of a composite index.
        composite_fields: JSON string of composite field definitions.
        created_at: Unix timestamp (seconds).
    """

    id: str
    collection_id: str
    project_id: str
    field_path: str
    index_type: Literal["asc", "desc", "array"]
    composite: int
    composite_fields: str
    created_at: int


# ---------------------------------------------------------------------------
# Vault / Storage types
# ---------------------------------------------------------------------------

AccessLevel = Literal["public", "private", "authenticated"]


@dataclass
class VaultFolder:
    """A folder in Vault storage.

    Attributes:
        id: Folder identifier.
        project_id: Owning project ID.
        name: Folder name.
        parent_folder_id: Parent folder ID, if nested.
        owner_user_id: User who owns this folder.
        access: Access level for the folder.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    access: AccessLevel
    created_at: int
    parent_folder_id: Optional[str] = None
    owner_user_id: Optional[str] = None


@dataclass
class VaultFile:
    """A file stored in Vault.

    Attributes:
        id: File identifier.
        project_id: Owning project ID.
        folder_id: Containing folder ID.
        owner_user_id: User who uploaded this file.
        filename: Original filename.
        r2_key: Internal storage key.
        mime_type: MIME type of the file.
        size_bytes: File size in bytes.
        access: Access level for the file.
        metadata: Arbitrary key-value metadata.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    filename: str
    r2_key: str
    size_bytes: int
    access: AccessLevel
    created_at: int
    updated_at: int
    folder_id: Optional[str] = None
    owner_user_id: Optional[str] = None
    mime_type: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MultipartUploadInit:
    """Response when initiating a multipart upload.

    Attributes:
        file_id: Assigned file ID.
        upload_url: Pre-signed URL for uploading.
        upload_id: Multipart upload ID.
        r2_key: Internal storage key.
    """

    file_id: str
    upload_url: str
    upload_id: str
    r2_key: str


@dataclass
class DownloadUrl:
    """Pre-signed download URL for a Vault file.

    Attributes:
        url: The download URL.
        expires_in: Seconds until the URL expires, if applicable.
        filename: Original filename.
        mime_type: MIME type of the file.
        size_bytes: File size in bytes.
    """

    url: str
    filename: str
    size_bytes: int
    expires_in: Optional[int] = None
    mime_type: Optional[str] = None


@dataclass
class VaultListFilesResult:
    """Paginated result when listing Vault files.

    Attributes:
        files: List of files in the current page.
        next_cursor: Cursor for the next page, if available.
    """

    files: List[VaultFile]
    next_cursor: Optional[str] = None


# ---------------------------------------------------------------------------
# Signal / Notification types
# ---------------------------------------------------------------------------

SignalPriority = Literal["low", "normal", "high"]


@dataclass
class SignalTopic:
    """A notification topic that users can subscribe to.

    Attributes:
        id: Topic identifier.
        project_id: Owning project ID.
        name: Topic name.
        description: Human-readable description.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    created_at: int
    description: Optional[str] = None


@dataclass
class SignalSubscription:
    """A user's subscription to a notification topic.

    Attributes:
        id: Subscription identifier.
        topic_id: The topic being subscribed to.
        user_id: The subscribing user.
        active: Whether the subscription is active.
        created_at: Unix timestamp (seconds).
    """

    id: str
    topic_id: str
    user_id: str
    active: bool
    created_at: int


@dataclass
class SignalNotificationAction:
    """An action button attached to a notification.

    Attributes:
        id: Action identifier.
        label: Display label for the action.
        data: Arbitrary data payload for the action.
    """

    id: str
    label: str
    data: Optional[Dict[str, Any]] = None


@dataclass
class SignalNotificationPayload:
    """Full notification payload received by a user.

    Attributes:
        id: Notification identifier.
        type: Notification type string.
        title: Notification title.
        body: Notification body text.
        data: Arbitrary payload data.
        image_url: URL to an image to display.
        icon_url: URL to an icon to display.
        priority: Delivery priority.
        topic: Topic name, if sent to a topic.
        sender_user_id: ID of the sending user.
        sender_display_name: Display name of the sender.
        actions: Action buttons.
        created_at: Unix timestamp (seconds).
        expires_at: Unix timestamp (seconds) when the notification expires.
    """

    id: str
    type: str
    body: str
    data: Dict[str, Any]
    priority: SignalPriority
    actions: List[SignalNotificationAction]
    created_at: int
    title: Optional[str] = None
    image_url: Optional[str] = None
    icon_url: Optional[str] = None
    topic: Optional[str] = None
    sender_user_id: Optional[str] = None
    sender_display_name: Optional[str] = None
    expires_at: Optional[int] = None


@dataclass
class SignalMessage:
    """A sent notification message record.

    Attributes:
        id: Message identifier.
        topic_id: Target topic ID, if topic-based.
        target_user_id: Target user ID, if direct.
        title: Message title.
        body: Message body.
        type: Message type string.
        data: Arbitrary payload data.
        image_url: URL to an image.
        icon_url: URL to an icon.
        priority: Delivery priority.
        status: Delivery status.
        recipient_count: Number of recipients.
        created_at: Unix timestamp (seconds).
        expires_at: Unix timestamp (seconds) when the message expires.
    """

    id: str
    body: str
    type: str
    data: Dict[str, Any]
    priority: SignalPriority
    status: str
    recipient_count: int
    created_at: int
    topic_id: Optional[str] = None
    target_user_id: Optional[str] = None
    title: Optional[str] = None
    image_url: Optional[str] = None
    icon_url: Optional[str] = None
    expires_at: Optional[int] = None


@dataclass
class SignalSendOptions:
    """Options for sending a notification via Signal.

    Attributes:
        body: Notification body text (required).
        title: Notification title.
        type: Notification type string.
        data: Arbitrary payload data.
        image_url: URL to an image.
        icon_url: URL to an icon.
        priority: Delivery priority.
        actions: Action buttons.
        ttl_seconds: Time-to-live in seconds.
    """

    body: str
    title: Optional[str] = None
    type: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    image_url: Optional[str] = None
    icon_url: Optional[str] = None
    priority: Optional[SignalPriority] = None
    actions: Optional[List[SignalNotificationAction]] = None
    ttl_seconds: Optional[int] = None


# ---------------------------------------------------------------------------
# Mart / Commerce types
# ---------------------------------------------------------------------------

MartCurrencyType = Literal["soft", "hard", "premium"]
MartItemType = Literal["consumable", "durable", "subscription"]
MartTransactionType = Literal["purchase", "grant", "spend", "refund", "transfer"]
MartTransactionStatus = Literal["pending", "completed", "failed", "reversed"]
MartPaymentProvider = Literal["stripe", "nowpayments", "paystack", "flutterwave", "custom"]


@dataclass
class MartCurrency:
    """A virtual currency definition.

    Attributes:
        id: Currency identifier.
        project_id: Owning project ID.
        name: Human-readable currency name.
        code: Short currency code.
        type: Currency type classification.
        purchasable: Whether the currency can be purchased with real money.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    code: str
    type: MartCurrencyType
    purchasable: bool
    created_at: int


@dataclass
class MartCatalog:
    """An item catalog in the marketplace.

    Attributes:
        id: Catalog identifier.
        project_id: Owning project ID.
        name: Catalog name.
        version: Catalog version string.
        active: Whether the catalog is active.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    version: str
    active: bool
    created_at: int
    updated_at: int


@dataclass
class MartItemPrice:
    """Price of an item in a specific currency.

    Attributes:
        currency_code: The currency code.
        amount: The price amount.
    """

    currency_code: str
    amount: float


@dataclass
class MartItem:
    """An item available for purchase in a catalog.

    Attributes:
        id: Item identifier.
        catalog_id: Catalog this item belongs to.
        name: Item name.
        sku: Stock-keeping unit identifier.
        type: Item type classification.
        prices: List of prices in various currencies.
        metadata: Arbitrary key-value metadata.
        active: Whether the item is currently available.
        created_at: Unix timestamp (seconds).
    """

    id: str
    catalog_id: str
    name: str
    sku: str
    type: MartItemType
    prices: List[MartItemPrice]
    active: bool
    created_at: int
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MartWallet:
    """A user's wallet for a specific currency.

    Attributes:
        id: Wallet identifier.
        currency_id: Currency ID for this wallet.
        currency_code: Short currency code.
        currency_name: Human-readable currency name.
        balance: Current balance.
        updated_at: Unix timestamp (seconds).
        created_at: Unix timestamp (seconds).
    """

    id: str
    currency_id: str
    currency_code: str
    currency_name: str
    balance: float
    updated_at: int
    created_at: int


@dataclass
class MartInventoryItem:
    """An item in a user's inventory.

    Attributes:
        id: Inventory entry identifier.
        item_id: Reference to the catalog item.
        sku: Stock-keeping unit identifier.
        name: Item name.
        type: Item type classification.
        quantity: Number of this item owned.
        instance_data: Per-instance data, if applicable.
        acquired_at: Unix timestamp (seconds) when acquired.
        expires_at: Unix timestamp (seconds) when the item expires.
    """

    id: str
    item_id: str
    sku: str
    name: str
    type: MartItemType
    quantity: int
    acquired_at: int
    instance_data: Optional[Dict[str, Any]] = None
    expires_at: Optional[int] = None


@dataclass
class MartTransaction:
    """A marketplace transaction record.

    Attributes:
        id: Transaction identifier.
        project_id: Owning project ID.
        user_id: User involved in the transaction.
        type: Transaction type.
        currency_id: Currency used.
        amount: Transaction amount.
        balance_before: Balance before the transaction.
        balance_after: Balance after the transaction.
        ref_id: Reference ID for the related entity.
        ref_type: Type of the referenced entity.
        status: Transaction status.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    user_id: str
    type: MartTransactionType
    currency_id: str
    amount: float
    balance_before: float
    balance_after: float
    status: MartTransactionStatus
    created_at: int
    ref_id: Optional[str] = None
    ref_type: Optional[str] = None


@dataclass
class MartPaymentConfig:
    """Payment provider configuration.

    Attributes:
        id: Config identifier.
        project_id: Owning project ID.
        provider: Payment provider name.
        credentials: Provider-specific credentials.
        webhook_secret: Webhook signing secret.
        currency: Default currency code.
        active: Whether this config is active.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    provider: MartPaymentProvider
    credentials: Dict[str, Any]
    currency: str
    active: bool
    created_at: int
    webhook_secret: Optional[str] = None


# ---------------------------------------------------------------------------
# Brain / AI types
# ---------------------------------------------------------------------------

BrainProvider = Literal["workers_ai", "openai", "anthropic", "custom"]
BrainMessageRole = Literal["user", "assistant", "system"]
BrainModerationVerdict = Literal["approved", "rejected", "review"]


@dataclass
class BrainProviderConfig:
    """AI provider configuration.

    Attributes:
        id: Config identifier.
        provider: AI provider name.
        endpoint_url: Custom endpoint URL.
        default_model: Default model identifier.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    provider: BrainProvider
    created_at: int
    updated_at: int
    endpoint_url: Optional[str] = None
    default_model: Optional[str] = None


@dataclass
class BrainAgent:
    """An AI agent configuration.

    Attributes:
        id: Agent identifier.
        name: Agent name.
        provider: AI provider.
        model: Model identifier override.
        system_prompt: System prompt for the agent.
        temperature: Sampling temperature.
        max_tokens: Maximum tokens to generate.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    name: str
    provider: BrainProvider
    temperature: float
    max_tokens: int
    created_at: int
    updated_at: int
    model: Optional[str] = None
    system_prompt: Optional[str] = None


@dataclass
class BrainTokensUsed:
    """Token usage breakdown for a chat response.

    Attributes:
        input: Number of input tokens.
        output: Number of output tokens.
        total: Total tokens consumed.
    """

    input: int
    output: int
    total: int


@dataclass
class BrainChatResponse:
    """Response from a Brain chat completion.

    Attributes:
        response: The generated text response.
        conversation_id: ID of the conversation.
        tokens_used: Token usage breakdown.
    """

    response: str
    conversation_id: str
    tokens_used: BrainTokensUsed


@dataclass
class BrainMessage:
    """A single message in a Brain conversation.

    Attributes:
        role: The role of the message sender.
        content: Message text content.
        created_at: Unix timestamp (seconds).
    """

    role: BrainMessageRole
    content: str
    created_at: int


@dataclass
class BrainConversation:
    """A Brain conversation with message history.

    Attributes:
        id: Conversation identifier.
        agent_id: Associated agent ID.
        user_id: User who owns this conversation.
        context_key: Optional context key for grouping conversations.
        created_at: Unix timestamp (seconds).
        messages: List of messages in the conversation.
    """

    id: str
    agent_id: str
    user_id: str
    created_at: int
    messages: List[BrainMessage]
    context_key: Optional[str] = None


@dataclass
class BrainModerationResult:
    """Result of content moderation.

    Attributes:
        result: Moderation verdict.
        confidence: Confidence score (0.0 to 1.0).
        categories: Per-category scores.
    """

    result: BrainModerationVerdict
    confidence: float
    categories: Dict[str, float]


@dataclass
class BrainModerationLog:
    """Logged moderation event.

    Attributes:
        id: Log entry identifier.
        content_type: Type of content moderated.
        content_ref: Reference to the moderated content.
        result: Moderation result string.
        confidence: Confidence score.
        categories: JSON string of category scores.
        created_at: Unix timestamp (seconds).
    """

    id: str
    content_type: str
    result: str
    confidence: float
    categories: str
    created_at: int
    content_ref: Optional[str] = None


# ---------------------------------------------------------------------------
# Code / Serverless types
# ---------------------------------------------------------------------------

GCHookTrigger = Literal[
    "id.onSignup",
    "id.onSignin",
    "id.onSignout",
    "id.onPasswordReset",
    "doc.onCreate",
    "doc.onUpdate",
    "doc.onDelete",
    "mart.onPurchase",
    "mart.onPayment",
    "sync.onRoomCreate",
    "sync.onRoomClose",
    "sync.onPlayerJoin",
    "sync.onPlayerLeave",
    "vault.onUpload",
    "vault.onDelete",
    "signal.onDeliver",
]

CodeFunctionType = Literal["function", "hook"]
CodeTriggerType = Literal["http", "hook"]


@dataclass
class CodeFunction:
    """A serverless function or webhook.

    Attributes:
        id: Function identifier.
        name: Function name.
        slug: URL-safe slug.
        type: Whether this is a plain function or a hook.
        trigger_event: The hook trigger event, if type is ``'hook'``.
        code: Function source code.
        runtime: Execution runtime.
        active: Whether the function is enabled.
        description: Human-readable description.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    name: str
    slug: str
    type: CodeFunctionType
    runtime: str
    active: bool
    created_at: int
    updated_at: int
    trigger_event: Optional[GCHookTrigger] = None
    code: Optional[str] = None
    description: Optional[str] = None


@dataclass
class CodeInvocation:
    """Record of a serverless function invocation.

    Attributes:
        id: Invocation identifier.
        function_id: The invoked function's ID.
        trigger_type: How the function was triggered.
        duration_ms: Execution duration in milliseconds.
        status_code: HTTP status code of the response.
        success: Whether the invocation succeeded.
        invoked_at: Unix timestamp (seconds).
    """

    id: str
    function_id: str
    trigger_type: CodeTriggerType
    duration_ms: int
    status_code: int
    success: bool
    invoked_at: int


# ---------------------------------------------------------------------------
# Pulse / Config types
# ---------------------------------------------------------------------------

ValueType = Literal["string", "number", "boolean", "json"]
RolloutType = Literal["all", "percentage", "segment", "user_list"]


@dataclass
class PulseEnvironment:
    """A deployment environment for Pulse configs and flags.

    Attributes:
        id: Environment identifier.
        project_id: Owning project ID.
        name: Environment name.
        created_at: Unix timestamp (seconds).
    """

    id: str
    project_id: str
    name: str
    created_at: int


@dataclass
class PulseConfig:
    """A remote configuration value.

    Attributes:
        key: Configuration key.
        value: The configuration value (type depends on ``value_type``).
        value_type: The type of the value.
        version: Config version number.
        description: Human-readable description.
    """

    key: str
    value: Any
    value_type: ValueType
    version: int
    description: Optional[str] = None


@dataclass
class PulseFlag:
    """A feature flag.

    Attributes:
        key: Flag key.
        enabled: Whether the flag is enabled.
        rollout_type: How the flag is rolled out.
        rollout_percentage: Percentage of users who see the flag (0–100).
        version: Flag version number.
    """

    key: str
    enabled: bool
    rollout_type: RolloutType
    rollout_percentage: float
    version: int


# ---------------------------------------------------------------------------
# Scope / Analytics types
# ---------------------------------------------------------------------------

ScopeDashboardWidgetType = Literal["metric", "chart", "table", "funnel"]


@dataclass
class TrackEventPayload:
    """Payload for tracking an analytics event.

    Attributes:
        event_name: Name of the event.
        user_id: User who triggered the event.
        session_id: Session identifier.
        platform: Platform string (e.g. ``'web'``, ``'ios'``).
        properties: Arbitrary event properties.
    """

    event_name: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    platform: Optional[str] = None
    properties: Optional[Dict[str, Any]] = None


@dataclass
class ScopeMetrics:
    """Aggregate user engagement metrics.

    Attributes:
        dau: Daily active users.
        wau: Weekly active users.
        mau: Monthly active users.
    """

    dau: int
    wau: int
    mau: int


@dataclass
class ScopeFunnel:
    """A conversion funnel definition.

    Attributes:
        id: Funnel identifier.
        name: Funnel name.
        steps: Ordered list of event names.
        conversion_window_hours: Hours within which all steps must occur.
        created_at: Unix timestamp (seconds).
    """

    id: str
    name: str
    steps: List[str]
    conversion_window_hours: int
    created_at: int


@dataclass
class ScopeDashboardWidget:
    """A widget on an analytics dashboard.

    Attributes:
        type: Widget type.
        title: Widget title.
        config: Widget-specific configuration.
    """

    type: ScopeDashboardWidgetType
    title: str
    config: Dict[str, Any]


@dataclass
class ScopeDashboard:
    """An analytics dashboard.

    Attributes:
        id: Dashboard identifier.
        name: Dashboard name.
        widgets: List of widgets.
        created_at: Unix timestamp (seconds).
        updated_at: Unix timestamp (seconds).
    """

    id: str
    name: str
    widgets: List[ScopeDashboardWidget]
    created_at: int
    updated_at: int


@dataclass
class FunnelStepResult:
    """Result for a single step in a funnel analysis.

    Attributes:
        step: Event name for this step.
        users: Number of users who reached this step.
        conversion_rate: Conversion rate from the previous step (0.0–1.0).
    """

    step: str
    users: int
    conversion_rate: float


# ---------------------------------------------------------------------------
# Sync / Multiplayer types
# ---------------------------------------------------------------------------

SyncRoomStatus = Literal["waiting", "active", "closed"]
SyncVisibility = Literal["public", "private"]
SyncMode = Literal["authoritative", "p2p", "hybrid"]
SyncConnectionState = Literal["connecting", "connected", "disconnected", "error"]
SyncRoomEventType = Literal[
    "state_update", "player_update", "event", "room_state", "error", "ping", "pong"
]

SYNC_CLOSE_CODES: Dict[str, int] = {
    "CLEAN": 1000,
    "NETWORK_DROP": 1006,
    "ROOM_FULL": 4001,
    "ROOM_CLOSED": 4002,
}


@dataclass
class SyncRoom:
    """A multiplayer room.

    Attributes:
        id: Room identifier.
        project_id: Owning project ID.
        template_id: Template used to create the room.
        name: Room name.
        status: Current room status.
        current_players: Number of currently connected players.
        max_players: Maximum allowed players.
        state: Shared room state.
        region: Server region.
        created_at: Unix timestamp (seconds).
        closed_at: Unix timestamp (seconds) when the room was closed.
    """

    id: str
    project_id: str
    status: SyncRoomStatus
    current_players: int
    max_players: int
    state: Dict[str, Any]
    created_at: int
    template_id: Optional[str] = None
    name: Optional[str] = None
    region: Optional[str] = None
    closed_at: Optional[int] = None


@dataclass
class SyncRoomTemplate:
    """Template for creating multiplayer rooms.

    Attributes:
        id: Template identifier.
        name: Template name.
        max_players: Default max players.
        visibility: Room visibility.
        sync_mode: Synchronisation mode.
        initial_state: Default initial room state.
        created_at: Unix timestamp (seconds).
    """

    id: str
    name: str
    max_players: int
    visibility: SyncVisibility
    sync_mode: SyncMode
    initial_state: Dict[str, Any]
    created_at: int


@dataclass
class GlobioRoomEvent:
    """An event received from a Sync room WebSocket connection.

    Attributes:
        type: Event type.
        payload: Event payload.
        user_id: User who triggered the event, if applicable.
    """

    type: SyncRoomEventType
    payload: Dict[str, Any]
    user_id: Optional[str] = None
