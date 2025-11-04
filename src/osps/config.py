from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class AuthConfig(BaseModel):
    method: str = Field(pattern="^(device_code|client_credentials)$")
    clientId: str
    clientSecretRef: Optional[str] = None
    scopes: List[str]
    authorityHost: str

class TenantConfig(BaseModel):
    tenantId: str
    auth: AuthConfig

class DiscoveryConfig(BaseModel):
    includeSitePatterns: List[str]
    excludeSitePatterns: List[str] = []
    includeLibraryPatterns: List[str]
    excludeLibraryPatterns: List[str] = []
    maxConcurrency: int = 4
    pageSize: int = 200

class PathSanitization(BaseModel):
    replaceChars: Dict[str, str]
    maxLength: int = 180
    normalizeUnicode: bool = True

class MappingConfig(BaseModel):
    targetRoot: str
    nameTemplate: str = "{siteName}__{libraryName}"
    pathSanitization: PathSanitization
    collisionPolicy: str = Field(pattern="^(suffix-counter|fail)$")

class SynoAuth(BaseModel):
    type: str = Field(pattern="^(key|password)$")
    privateKeyPath: Optional[str] = None
    passwordSecretRef: Optional[str] = None

class SynoPerms(BaseModel):
    owner: str
    group: str
    mode: str

class SynoApi(BaseModel):
    enabled: bool = False
    baseUrl: str
    apiUser: str
    apiPasswordSecretRef: Optional[str] = None
    verifyTls: bool = True

class SynologyConfig(BaseModel):
    method: str = Field(pattern="^(ssh|api)$")
    host: str
    port: int = 22
    username: str
    auth: SynoAuth
    sharedFolderPerms: SynoPerms
    dsmApi: SynoApi

class ScheduleConfig(BaseModel):
    enabled: bool = False
    cron: str = "*/30 * * * *"

class FiltersConfig(BaseModel):
    include: List[str] = []
    exclude: List[str] = ["~$*", "*.tmp", "*.lock"]

class ThrottleConfig(BaseModel):
    bandwidthKbps: int = 0
    maxParallelTransfers: int = 4

class SyncConfig(BaseModel):
    tool: str = Field(pattern="^(rclone|native)$")
    rcloneRemoteName: str = "sharepoint"
    direction: str = "cloud_to_local"
    deleteBehavior: str = Field(pattern="^(no_delete|trash_only|mirror)$")
    schedule: ScheduleConfig = ScheduleConfig()
    filters: FiltersConfig = FiltersConfig()
    throttle: ThrottleConfig = ThrottleConfig()
    dryRun: bool = True

class MetricsConfig(BaseModel):
    enabled: bool = True
    port: int = 9093

class TelemetryConfig(BaseModel):
    logLevel: str = "info"
    logFile: str = "./logs/osps.log"
    structuredJson: bool = True
    metrics: MetricsConfig = MetricsConfig()

class AppConfig(BaseModel):
    version: str = "1.0"
    tenant: TenantConfig
    discovery: DiscoveryConfig
    mapping: MappingConfig
    synology: SynologyConfig
    sync: SyncConfig
    telemetry: TelemetryConfig
