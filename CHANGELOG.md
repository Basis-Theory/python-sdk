# [8.3.0](https://github.com/Basis-Theory/python-sdk/compare/v8.2.0...v8.3.0) (2026-12-28)


### Features

* **ENG-15434:** add IP allowlists for Proxies and Applications in Python SDK ([#165](https://github.com/Basis-Theory/python-sdk/issues/165)) ([652179e](https://github.com/Basis-Theory/python-sdk/commit/652179e485d5ad01f028d033d23d18741a719413))

# [8.2.0](https://github.com/Basis-Theory/python-sdk/compare/v8.1.1...v8.2.0) (2026-12-16)


### Features

* **ENG-15070:** fix Apple Pay and Google Pay response mismatches ([#159](https://github.com/Basis-Theory/python-sdk/issues/159)) ([3574fb9](https://github.com/Basis-Theory/python-sdk/commit/3574fb962aef9a09cf2755552675181d220ddb50))
* **ENG-15089:** expose decryption_failed on token extras in Python SDK ([#155](https://github.com/Basis-Theory/python-sdk/issues/155)) ([058fb16](https://github.com/Basis-Theory/python-sdk/commit/058fb16106ba271054b75e8b7579229cccf22029)), closes [#154](https://github.com/Basis-Theory/python-sdk/issues/154)

## [8.1.1](https://github.com/Basis-Theory/python-sdk/compare/v8.1.0...v8.1.1) (2026-11-19)


### Bug Fixes

* **ENG-13022:** type network token delete conflicts in Python SDK ([#153](https://github.com/Basis-Theory/python-sdk/issues/153)) ([ee45eba](https://github.com/Basis-Theory/python-sdk/commit/ee45eba822c36188e21c39c44586b790f9569364))

# [8.1.0](https://github.com/Basis-Theory/python-sdk/compare/v8.0.0...v8.1.0) (2026-11-17)


### Features

* add runtime.execution_role to Reactors and Proxy code transforms ([#152](https://github.com/Basis-Theory/python-sdk/issues/152)) ([c1144e8](https://github.com/Basis-Theory/python-sdk/commit/c1144e841d7a8964ca3d600ee6b2753e524df593))

# [8.0.0](https://github.com/Basis-Theory/python-sdk/compare/v7.4.0...v8.0.0) (2026-11-03)


* feat(ENG-14143)!: return typed objects from applePay.delete and googlePay.delete ([#150](https://github.com/Basis-Theory/python-sdk/issues/150)) ([6194813](https://github.com/Basis-Theory/python-sdk/commit/61948139ca2cd83802ef5e9132703549639dc86f))


### Features

* **ENG-13226:** expose network token descriptions in Python SDK ([#149](https://github.com/Basis-Theory/python-sdk/issues/149)) ([aae5b98](https://github.com/Basis-Theory/python-sdk/commit/aae5b98efff75d1915260308c881beeeebcaf214))


### BREAKING CHANGES

* applePay.delete and googlePay.delete now return ApplePayDeleteResponse and GooglePayDeleteResponse instead of string.

# [7.4.0](https://github.com/Basis-Theory/python-sdk/compare/v7.3.0...v7.4.0) (2026-10-16)


### Features

* add Reactor and Proxy runtime log search ([d3ec486](https://github.com/Basis-Theory/python-sdk/commit/d3ec4863feb4f784eaed59ef1c3e73ac548f799f))

# [7.3.0](https://github.com/Basis-Theory/python-sdk/compare/v7.2.1...v7.3.0) (2026-10-01)


### Features

* add Events listing with cursor pagination ([6b1b8f7](https://github.com/Basis-Theory/python-sdk/commit/6b1b8f7ad57156c16c58438ec8dd178d22a7460d))

## [7.2.1](https://github.com/Basis-Theory/python-sdk/compare/v7.2.0...v7.2.1) (2026-09-16)


### Bug Fixes

* remove redundant Python release build ([67a5508](https://github.com/Basis-Theory/python-sdk/commit/67a550850f6bf9993e7c9b63a0521a2ff915f994))

# [7.2.0](https://github.com/Basis-Theory/python-sdk/compare/v7.1.0...v7.2.0) (2026-09-16)


### Features

* add proxy hostname transfer, runtime log options, and account updater merchant header ([ec88af9](https://github.com/Basis-Theory/python-sdk/commit/ec88af9d4e986f202e146eb4aaa7ee684aa4ecaa))

# [7.1.0](https://github.com/Basis-Theory/python-sdk/compare/v7.0.0...v7.1.0) (2026-09-11)


### Features

* **ENG-11715:** resolve US and EU environments to regional hosts ([#142](https://github.com/Basis-Theory/python-sdk/issues/142)) ([5c1c6d8](https://github.com/Basis-Theory/python-sdk/commit/5c1c6d852618bffc25d2c307923505d4e724ee03))

# [7.0.0](https://github.com/Basis-Theory/python-sdk/compare/v6.0.1...v7.0.0) (2026-07-15)


### Features

* add async Reactor SDK contract ([43d39fe](https://github.com/Basis-Theory/python-sdk/commit/43d39fe613111601ad02607cfd2dc9754de5cccc))


### BREAKING CHANGES

* Reactor request and response models now use ReactorRuntime instead of Runtime for runtime configuration.

## [6.0.1](https://github.com/Basis-Theory/python-sdk/compare/v6.0.0...v6.0.1) (2026-07-07)


### Bug Fixes

* keep persisted app-token creds so semantic-release can push write-back ([#138](https://github.com/Basis-Theory/python-sdk/issues/138)) ([b82a24e](https://github.com/Basis-Theory/python-sdk/commit/b82a24ee24b3728b39856f511821f5cb0a13632a))

# [6.0.0](https://github.com/Basis-Theory/python-sdk/compare/v5.10.0...v6.0.0) (2026-06-05)


* feat!: Major updates ([#131](https://github.com/Basis-Theory/python-sdk/issues/131)) ([3cb347a](https://github.com/Basis-Theory/python-sdk/commit/3cb347ac4a95b0e0dedaf55da33881f46d49006c))


### BREAKING CHANGES

* See below

#### Environment

- **Minimum Python is now 3.10** (was 3.8). Python 3.8 (EOL Oct 2024) and 3.9 (EOL Oct 2025) are no longer supported. This is a toolchain change, not a code change.
- `pydantic-core` is now upper-bounded to `>=2.18.2,<3.0.0`. Only affects consumers who explicitly pin `pydantic-core` 3.x (which does not yet exist).

#### Behavioral change — automatic retries now default to 2

The client previously performed effectively **0** automatic retries by default; it now defaults to **2**. Retries also now fire on connection errors (`httpx.ConnectError` / `RemoteProtocolError`) in addition to `408/409/429/5xx`. You will see automatic retries — and retried side effects — where there previously were none. To restore the old behavior, pass `max_retries=0` to the client constructor:

```python
client = BasisTheory(api_key=..., max_retries=0)
```

#### Generator breaking changes

1. **Pagination types gained a second type parameter.** `SyncPager[T]` / `AsyncPager[T]` are now `SyncPager[T, R]` / `AsyncPager[T, R]` (where `R` is the parsed paginated-list response model), and the `.response` attribute changed type from `Optional[BaseHttpResponse]` to `R`. Runtime iteration is **unchanged** — `for x in pager`, `pager.next_page()`, `pager.iter_items()`, `.items`, `.has_next` all behave identically. This only breaks consumers who name `SyncPager[...]` / `AsyncPager[...]` explicitly in a type annotation, or who read `pager.response` for its old type. Fix: add the second type argument, or drop the explicit annotation (inference still works).

2. **`tokens.detokenize(request=...)` is now required.** The `request` parameter lost its `= None` default. Calling `detokenize()` with no body no longer type-checks — but that call already returned a 400 at runtime, so real callers are unaffected.

#### API definition changes (apply to all Basis Theory SDKs)

These come from changes to the API definition and alter the generated SDK surface in this language:

1. **`application_keys.list` — parameters renamed.** The application-id path parameter and the key-id query filter previously both generated as `id` (the path arg was emitted as `id_` to avoid the collision); the upgraded generator rejects the collision. The path argument is now `id` and the key-id filter is now `key_id`:

   ```python
   # before
   client.application_keys.list(id_="app_id", id=["key_id"])
   # after
   client.application_keys.list(id="app_id", key_id=["key_id"])
   ```

2. **`tenants.connections.delete` no longer returns a body.** The `204` success response previously deserialized to `CreateTenantConnectionResponse`; it now returns `None`. Remove any code reading a return value from this call.

3. **`tenants.members.list` is now paginated.** Its return type changed from `TenantMemberResponsePaginatedList` to `SyncPager[TenantMemberResponse, ...]` (async: `AsyncPager`). Iterate the result (`for member in client.tenants.members.list(...)`) instead of reading a `.data` list off a single response object.

4. **`enrichments` card-details method renamed.** `client.enrichments.getcarddetails(...)` is now `client.enrichments.card_details(...)` (signature otherwise unchanged — still takes `bin`).

5. **Tenant owner-transfer method moved and renamed.** `client.tenants.owner_transfer(member_id=...)` is now `client.tenants.owner.transfer(member_id=...)` and accepts an optional `idempotency_key`. The old `client.tenants.owner_transfer(...)` path has been removed.

# [6.0.0](https://github.com/Basis-Theory/python-sdk/compare/v5.10.0...v6.0.0) (2026-06-05)


* feat!: Major updates ([#131](https://github.com/Basis-Theory/python-sdk/issues/131)) ([3cb347a](https://github.com/Basis-Theory/python-sdk/commit/3cb347ac4a95b0e0dedaf55da33881f46d49006c))


### BREAKING CHANGES

* See below

#### Environment

- **Minimum Python is now 3.10** (was 3.8). Python 3.8 (EOL Oct 2024) and 3.9 (EOL Oct 2025) are no longer supported. This is a toolchain change, not a code change.
- `pydantic-core` is now upper-bounded to `>=2.18.2,<3.0.0`. Only affects consumers who explicitly pin `pydantic-core` 3.x (which does not yet exist).

#### Behavioral change — automatic retries now default to 2

The client previously performed effectively **0** automatic retries by default; it now defaults to **2**. Retries also now fire on connection errors (`httpx.ConnectError` / `RemoteProtocolError`) in addition to `408/409/429/5xx`. You will see automatic retries — and retried side effects — where there previously were none. To restore the old behavior, pass `max_retries=0` to the client constructor:

```python
client = BasisTheory(api_key=..., max_retries=0)
```

#### Generator breaking changes

1. **Pagination types gained a second type parameter.** `SyncPager[T]` / `AsyncPager[T]` are now `SyncPager[T, R]` / `AsyncPager[T, R]` (where `R` is the parsed paginated-list response model), and the `.response` attribute changed type from `Optional[BaseHttpResponse]` to `R`. Runtime iteration is **unchanged** — `for x in pager`, `pager.next_page()`, `pager.iter_items()`, `.items`, `.has_next` all behave identically. This only breaks consumers who name `SyncPager[...]` / `AsyncPager[...]` explicitly in a type annotation, or who read `pager.response` for its old type. Fix: add the second type argument, or drop the explicit annotation (inference still works).

2. **`tokens.detokenize(request=...)` is now required.** The `request` parameter lost its `= None` default. Calling `detokenize()` with no body no longer type-checks — but that call already returned a 400 at runtime, so real callers are unaffected.

#### API definition changes (apply to all Basis Theory SDKs)

These come from changes to the API definition and alter the generated SDK surface in this language:

1. **`application_keys.list` — parameters renamed.** The application-id path parameter and the key-id query filter previously both generated as `id` (the path arg was emitted as `id_` to avoid the collision); the upgraded generator rejects the collision. The path argument is now `id` and the key-id filter is now `key_id`:

   ```python
   # before
   client.application_keys.list(id_="app_id", id=["key_id"])
   # after
   client.application_keys.list(id="app_id", key_id=["key_id"])
   ```

2. **`tenants.connections.delete` no longer returns a body.** The `204` success response previously deserialized to `CreateTenantConnectionResponse`; it now returns `None`. Remove any code reading a return value from this call.

3. **`tenants.members.list` is now paginated.** Its return type changed from `TenantMemberResponsePaginatedList` to `SyncPager[TenantMemberResponse, ...]` (async: `AsyncPager`). Iterate the result (`for member in client.tenants.members.list(...)`) instead of reading a `.data` list off a single response object.

4. **`enrichments` card-details method renamed.** `client.enrichments.getcarddetails(...)` is now `client.enrichments.card_details(...)` (signature otherwise unchanged — still takes `bin`).

5. **Tenant owner-transfer method moved and renamed.** `client.tenants.owner_transfer(member_id=...)` is now `client.tenants.owner.transfer(member_id=...)` and accepts an optional `idempotency_key`. The old `client.tenants.owner_transfer(...)` path has been removed.

# [6.0.0](https://github.com/Basis-Theory/python-sdk/compare/v5.10.0...v6.0.0) (2026-06-05)


* feat!: Major updates ([#131](https://github.com/Basis-Theory/python-sdk/issues/131)) ([3cb347a](https://github.com/Basis-Theory/python-sdk/commit/3cb347ac4a95b0e0dedaf55da33881f46d49006c))


### BREAKING CHANGES

* See below

#### Environment

- **Minimum Python is now 3.10** (was 3.8). Python 3.8 (EOL Oct 2024) and 3.9 (EOL Oct 2025) are no longer supported. This is a toolchain change, not a code change.
- `pydantic-core` is now upper-bounded to `>=2.18.2,<3.0.0`. Only affects consumers who explicitly pin `pydantic-core` 3.x (which does not yet exist).

#### Behavioral change — automatic retries now default to 2

The client previously performed effectively **0** automatic retries by default; it now defaults to **2**. Retries also now fire on connection errors (`httpx.ConnectError` / `RemoteProtocolError`) in addition to `408/409/429/5xx`. You will see automatic retries — and retried side effects — where there previously were none. To restore the old behavior, pass `max_retries=0` to the client constructor:

```python
client = BasisTheory(api_key=..., max_retries=0)
```

#### Generator breaking changes

1. **Pagination types gained a second type parameter.** `SyncPager[T]` / `AsyncPager[T]` are now `SyncPager[T, R]` / `AsyncPager[T, R]` (where `R` is the parsed paginated-list response model), and the `.response` attribute changed type from `Optional[BaseHttpResponse]` to `R`. Runtime iteration is **unchanged** — `for x in pager`, `pager.next_page()`, `pager.iter_items()`, `.items`, `.has_next` all behave identically. This only breaks consumers who name `SyncPager[...]` / `AsyncPager[...]` explicitly in a type annotation, or who read `pager.response` for its old type. Fix: add the second type argument, or drop the explicit annotation (inference still works).

2. **`tokens.detokenize(request=...)` is now required.** The `request` parameter lost its `= None` default. Calling `detokenize()` with no body no longer type-checks — but that call already returned a 400 at runtime, so real callers are unaffected.

#### API definition changes (apply to all Basis Theory SDKs)

These come from changes to the API definition and alter the generated SDK surface in this language:

1. **`application_keys.list` — parameters renamed.** The application-id path parameter and the key-id query filter previously both generated as `id` (the path arg was emitted as `id_` to avoid the collision); the upgraded generator rejects the collision. The path argument is now `id` and the key-id filter is now `key_id`:

   ```python
   # before
   client.application_keys.list(id_="app_id", id=["key_id"])
   # after
   client.application_keys.list(id="app_id", key_id=["key_id"])
   ```

2. **`tenants.connections.delete` no longer returns a body.** The `204` success response previously deserialized to `CreateTenantConnectionResponse`; it now returns `None`. Remove any code reading a return value from this call.

3. **`tenants.members.list` is now paginated.** Its return type changed from `TenantMemberResponsePaginatedList` to `SyncPager[TenantMemberResponse, ...]` (async: `AsyncPager`). Iterate the result (`for member in client.tenants.members.list(...)`) instead of reading a `.data` list off a single response object.

4. **`enrichments` card-details method renamed.** `client.enrichments.getcarddetails(...)` is now `client.enrichments.card_details(...)` (signature otherwise unchanged — still takes `bin`).

5. **Tenant owner-transfer method moved and renamed.** `client.tenants.owner_transfer(member_id=...)` is now `client.tenants.owner.transfer(member_id=...)` and accepts an optional `idempotency_key`. The old `client.tenants.owner_transfer(...)` path has been removed.

# [5.10.0](https://github.com/Basis-Theory/python-sdk/compare/v5.9.0...v5.10.0) (2026-06-01)


### Features

* Add network token account endpoint ([c40e4d9](https://github.com/Basis-Theory/python-sdk/commit/c40e4d9a69a0c34b258269ada470e18624345478))

# [5.9.0](https://github.com/Basis-Theory/python-sdk/compare/v5.8.0...v5.9.0) (2026-05-20)


### Features

* update Vault API spec ([2d419ed](https://github.com/Basis-Theory/python-sdk/commit/2d419edb6b1ea31f6f4285651ee41bcd1a95908d))

# [5.8.0](https://github.com/Basis-Theory/python-sdk/compare/v5.7.0...v5.8.0) (2026-05-15)


### Features

* **SDK:** remove additionalProperties on AgenticCard ([4439b0e](https://github.com/Basis-Theory/python-sdk/commit/4439b0ecdcfdf9d57dc51171cbb9dd5c54171b76))

# [5.7.0](https://github.com/Basis-Theory/python-sdk/compare/v5.6.0...v5.7.0) (2026-05-15)


### Features

* **SDK:** update accountUpdatedJob request ([bd8da65](https://github.com/Basis-Theory/python-sdk/commit/bd8da65a06f3277067017d100bbb1bf91cdbb93f))

# [5.6.0](https://github.com/Basis-Theory/python-sdk/compare/v5.5.0...v5.6.0) (2026-05-06)


### Features

* **SDK:** update accountUpdatedJob Schema ([#117](https://github.com/Basis-Theory/python-sdk/issues/117)) ([19c00d1](https://github.com/Basis-Theory/python-sdk/commit/19c00d11cb9783d1c81bcceae4720755a5938054))

# [5.5.0](https://github.com/Basis-Theory/python-sdk/compare/v5.4.0...v5.5.0) (2026-04-08)


### Features

* Add Agentic ([#110](https://github.com/Basis-Theory/python-sdk/issues/110)) ([bcb33cf](https://github.com/Basis-Theory/python-sdk/commit/bcb33cfb4039f11e2b2d0c5767036863d4f02f98))

# [5.4.0](https://github.com/Basis-Theory/python-sdk/compare/v5.3.0...v5.4.0) (2026-03-31)


### Features

* Add metatdata to 3DS authenticate session ([b177b04](https://github.com/Basis-Theory/python-sdk/commit/b177b040d5c4bc8c5779fb13e84a6fb3453b1784))

# [5.3.0](https://github.com/Basis-Theory/python-sdk/compare/v5.2.0...v5.3.0) (2026-02-24)


### Features

* Updating API contracts ([#104](https://github.com/Basis-Theory/python-sdk/issues/104)) ([bc77d1a](https://github.com/Basis-Theory/python-sdk/commit/bc77d1a3dc493c13bdb3553b6676ddd8b351e507))

# [5.2.0](https://github.com/Basis-Theory/python-sdk/compare/v5.1.0...v5.2.0) (2026-02-04)


### Features

* Adding 3DS metadata attributes ([#102](https://github.com/Basis-Theory/python-sdk/issues/102)) ([8b92ca1](https://github.com/Basis-Theory/python-sdk/commit/8b92ca19011794e372113e4898d275ce003bbae7))

# [5.1.0](https://github.com/Basis-Theory/python-sdk/compare/v5.0.0...v5.1.0) (2026-01-27)


### Features

* add disable_detokenization to proxy configuration  ([a51a494](https://github.com/Basis-Theory/python-sdk/commit/a51a4948fd091f1771e86e70cd02217fe7feaad9))

# [5.0.0](https://github.com/Basis-Theory/python-sdk/compare/v4.2.0...v5.0.0) (2026-01-22)


### Features

* Updating Reactor Request objects ([4c4cee2](https://github.com/Basis-Theory/python-sdk/commit/4c4cee2d7d484a8fefcd68f1d5878723db985b3f))


### BREAKING CHANGES

* This version removes the existing Reactors Request objects for Reactors and Reactors Async, allowing the use of dynamic objects

# [4.2.0](https://github.com/Basis-Theory/python-sdk/compare/v4.1.0...v4.2.0) (2025-12-09)


### Features

* Change Reactor Runtime to object ([424a212](https://github.com/Basis-Theory/python-sdk/commit/424a212474e2fdfa3ed7edd7a17a9f7969681a38))

# [4.1.0](https://github.com/Basis-Theory/python-sdk/compare/v4.0.0...v4.1.0) (2025-12-02)


### Features

* supporting new environments ([8ee5248](https://github.com/Basis-Theory/python-sdk/commit/8ee5248f7bcf56a76be7c0eb1a57acb54bdb3412))

# [4.0.0](https://github.com/Basis-Theory/python-sdk/compare/v3.1.0...v4.0.0) (2025-10-30)


### Features

* renaming keys endpoint properties, and removing get tokens v1  ([#87](https://github.com/Basis-Theory/python-sdk/issues/87)) ([ae41a3a](https://github.com/Basis-Theory/python-sdk/commit/ae41a3a83b644b4d112650f2e3d050c97d95030f))


### BREAKING CHANGES

* The get tokens v1 endpoint was removed, and the properties of the keys endpoint were renamed

# [3.1.0](https://github.com/Basis-Theory/python-sdk/compare/v3.0.0...v3.1.0) (2025-08-22)


### Features

* Add DELETE endpoint for ApplePay ([26c9daa](https://github.com/Basis-Theory/python-sdk/commit/26c9daa54b0360cc2b2444ffb0ed4d205c12127d))

# [3.0.0](https://github.com/Basis-Theory/python-sdk/compare/v2.3.0...v3.0.0) (2025-08-14)


### Features

* Add Google Pay endpoints ([2ffa7b2](https://github.com/Basis-Theory/python-sdk/commit/2ffa7b2b10fb42a755fdaa7bda145a08eaf74190))


### BREAKING CHANGES

* Deprecating old Google Pay and Apple Pay endpoints

# [2.3.0](https://github.com/Basis-Theory/python-sdk/compare/v2.2.0...v2.3.0) (2025-07-29)


### Features

* Upgrade code generator and add LICENSE ([37fcabf](https://github.com/Basis-Theory/python-sdk/commit/37fcabf2b66606d7fd36cc0b7e8173e7d1284067))

# [2.2.0](https://github.com/Basis-Theory/python-sdk/compare/v2.1.0...v2.2.0) (2025-07-22)


### Features

* Add documents ([#75](https://github.com/Basis-Theory/python-sdk/issues/75)) ([ac6f95e](https://github.com/Basis-Theory/python-sdk/commit/ac6f95e27151194fa820195d1b871cebacce2b06))

# [2.1.0](https://github.com/Basis-Theory/python-sdk/compare/v2.0.0...v2.1.0) (2025-06-04)


### Features

* Add Apple Pay unlink support ([8621af2](https://github.com/Basis-Theory/python-sdk/commit/8621af25ffcdb02727cf15053d5726da12723621))

# [2.0.0](https://github.com/Basis-Theory/python-sdk/compare/v1.6.0...v2.0.0) (2025-05-20)


### Features

* Add Apple Pay Token support ([db73afb](https://github.com/Basis-Theory/python-sdk/commit/db73afb5a57eab810c681057d0dfbb1b0e19e36a))


### BREAKING CHANGES

* The old methods for using Apple Pay and Token Intents have moved to the "connection" namespace.

# [1.6.0](https://github.com/Basis-Theory/python-sdk/compare/v1.5.0...v1.6.0) (2025-05-07)


### Features

* add network tokens and 3ds co-badged cards props ([4aace4a](https://github.com/Basis-Theory/python-sdk/commit/4aace4a96c3f37cef8b4366dd0fcddab96c528f5))

# [1.5.0](https://github.com/Basis-Theory/python-sdk/compare/v1.4.0...v1.5.0) (2025-05-05)


### Features

* adds account updater endpoints ([#58](https://github.com/Basis-Theory/python-sdk/issues/58)) ([37a79f9](https://github.com/Basis-Theory/python-sdk/commit/37a79f9baba58071d1437c28a15cb12887f4ce7b))

# [1.4.0](https://github.com/Basis-Theory/python-sdk/compare/v1.3.0...v1.4.0) (2025-04-30)


### Features

* Add card fields to tokens and token-intents ([#57](https://github.com/Basis-Theory/python-sdk/issues/57)) ([a708b22](https://github.com/Basis-Theory/python-sdk/commit/a708b22fc48fecadd5b6c1af0328e406cef6b47d))

# [1.3.0](https://github.com/Basis-Theory/python-sdk/compare/v1.2.0...v1.3.0) (2025-04-02)


### Features

* Add registerAll to Apple Pay Domains and network token create ([80dba04](https://github.com/Basis-Theory/python-sdk/commit/80dba04f8932589e4e72a0ac3c09d8a92b4c2872))

# [1.2.0](https://github.com/Basis-Theory/python-sdk/compare/v1.1.0...v1.2.0) (2025-03-28)


### Features

* update threeds authentication props ([35147b3](https://github.com/Basis-Theory/python-sdk/commit/35147b30cc1f4a1cc44e7ec9ed60c42340f85de1))

# [1.1.0](https://github.com/Basis-Theory/python-sdk/compare/v1.0.0...v1.1.0) (2025-03-18)


### Features

* Apple Pay support ([ced1ba2](https://github.com/Basis-Theory/python-sdk/commit/ced1ba24deb30a27f6764a855efae89764476934))

# [1.0.0](https://github.com/Basis-Theory/python-sdk/compare/v0.7.1...v1.0.0) (2025-03-05)


### Features

* adding get token intents ([354f87f](https://github.com/Basis-Theory/python-sdk/commit/354f87fc05a98e0f996b218d884179434e7b09fe))


### BREAKING CHANGES

* Updated Token Usage response and removes expires_at from Applications

## [0.7.1](https://github.com/Basis-Theory/python-sdk/compare/v0.7.0...v0.7.1) (2025-01-31)


### Bug Fixes

* Add `network_token` to token intents ([2417b5d](https://github.com/Basis-Theory/python-sdk/commit/2417b5d13f1476d7b381dbd9812b670dbb4c1475))

# [0.7.0](https://github.com/Basis-Theory/python-sdk/compare/v0.6.0...v0.7.0) (2025-01-30)


### Features

* Add Google Pay Tokenization ([6b35761](https://github.com/Basis-Theory/python-sdk/commit/6b357619bba7db3259faf98d263c5d2f9c0cbbf5))

# [0.6.0](https://github.com/Basis-Theory/python-sdk/compare/v0.5.7...v0.6.0) (2025-01-27)


### Features

* Google Pay ([5750685](https://github.com/Basis-Theory/python-sdk/commit/5750685fb517ea6812bdf0244c9780c5ca19cc91))

## [0.5.7](https://github.com/Basis-Theory/python-sdk/compare/v0.5.6...v0.5.7) (2024-11-21)


### Bug Fixes

* Support correct PATCH content-type ([#38](https://github.com/Basis-Theory/python-sdk/issues/38)) ([ffb157d](https://github.com/Basis-Theory/python-sdk/commit/ffb157de1de43dfda02c02ddf9bfbc3c50477601))

## [0.5.6](https://github.com/Basis-Theory/python-sdk/compare/v0.5.5...v0.5.6) (2024-11-20)


### Bug Fixes

* Add token-intents ([#36](https://github.com/Basis-Theory/python-sdk/issues/36)) ([9da9a93](https://github.com/Basis-Theory/python-sdk/commit/9da9a937397abe9439e0f169fec3b0fe2e4ce25f))

## [0.5.5](https://github.com/Basis-Theory/python-sdk/compare/v0.5.4...v0.5.5) (2024-11-20)


### Bug Fixes

* Update to latest specs ([#35](https://github.com/Basis-Theory/python-sdk/issues/35)) ([ca12ab5](https://github.com/Basis-Theory/python-sdk/commit/ca12ab5deff5c80bca118cab30f279e70c365f5e))

## [0.5.4](https://github.com/Basis-Theory/python-sdk/compare/v0.5.3...v0.5.4) (2024-11-19)


### Bug Fixes

* permissions.list method ([#33](https://github.com/Basis-Theory/python-sdk/issues/33)) ([8db1e15](https://github.com/Basis-Theory/python-sdk/commit/8db1e15c573a267aef76c6aa13e7a8022de7d873))

## [0.5.3](https://github.com/Basis-Theory/python-sdk/compare/v0.5.2...v0.5.3) (2024-11-19)


### Bug Fixes

* Rename bank_account_verify method ([#32](https://github.com/Basis-Theory/python-sdk/issues/32)) ([439ae37](https://github.com/Basis-Theory/python-sdk/commit/439ae373d80755853eb3cf72c69a66a6fdde8594))

## [0.5.2](https://github.com/Basis-Theory/python-sdk/compare/v0.5.1...v0.5.2) (2024-11-19)


### Bug Fixes

* Fixes response object for bank-account-verify ([#30](https://github.com/Basis-Theory/python-sdk/issues/30)) ([d920427](https://github.com/Basis-Theory/python-sdk/commit/d92042768ee2c3b2346d7aebd7bb0ff6db12b9bc))

## [0.5.1](https://github.com/Basis-Theory/python-sdk/compare/v0.5.0...v0.5.1) (2024-11-19)


### Bug Fixes

* Add list members, fix response objects ([#29](https://github.com/Basis-Theory/python-sdk/issues/29)) ([c7fd645](https://github.com/Basis-Theory/python-sdk/commit/c7fd64593420efba4058789f331b2af7dfb09dff))

# [0.5.0](https://github.com/Basis-Theory/python-sdk/compare/v0.4.0...v0.5.0) (2024-11-19)


### Features

* Move 3DS session method ([#27](https://github.com/Basis-Theory/python-sdk/issues/27)) ([13fd9d1](https://github.com/Basis-Theory/python-sdk/commit/13fd9d14583c2ac5a1daf954b497ab227941276b))

# [0.4.0](https://github.com/Basis-Theory/python-sdk/compare/v0.3.2...v0.4.0) (2024-11-15)


### Features

* Add correlation id ([#26](https://github.com/Basis-Theory/python-sdk/issues/26)) ([9e164d4](https://github.com/Basis-Theory/python-sdk/commit/9e164d47b393cbfb3bdc863ce67ef2d8bcb68b24))

## [0.3.2](https://github.com/Basis-Theory/python-sdk/compare/v0.3.1...v0.3.2) (2024-11-05)


### Bug Fixes

* Re-add README ([#22](https://github.com/Basis-Theory/python-sdk/issues/22)) ([8865474](https://github.com/Basis-Theory/python-sdk/commit/886547424c745354754e4b066f4d4d63c757bc76))

## [0.3.1](https://github.com/Basis-Theory/python-sdk/compare/v0.3.0...v0.3.1) (2024-11-05)


### Bug Fixes

* Updated code generator ([#21](https://github.com/Basis-Theory/python-sdk/issues/21)) ([381d5b0](https://github.com/Basis-Theory/python-sdk/commit/381d5b0679c163f049579cdcaae6a961dff358fd))

# [0.3.0](https://github.com/Basis-Theory/python-sdk/compare/v0.2.0...v0.3.0) (2024-11-05)


### Features

* Adds 3DS, Token Intents, Enrichments, and Tenant Owner ([#19](https://github.com/Basis-Theory/python-sdk/issues/19)) ([eaf6424](https://github.com/Basis-Theory/python-sdk/commit/eaf64240012b0b8d9ce22a5879033c8a2044ae9b))

# [0.2.0](https://github.com/Basis-Theory/python-sdk/compare/v0.1.1...v0.2.0) (2024-11-01)


### Features

* 3DS and Webhook Notify Email ([#16](https://github.com/Basis-Theory/python-sdk/issues/16)) ([4850616](https://github.com/Basis-Theory/python-sdk/commit/48506167eef57b37d030e460ff10cfef0a9c7390))

## [0.1.1](https://github.com/Basis-Theory/python-sdk/compare/v0.1.0...v0.1.1) (2024-10-31)


### Bug Fixes

* Add changelog to fern ignore ([#15](https://github.com/Basis-Theory/python-sdk/issues/15)) ([1d6615c](https://github.com/Basis-Theory/python-sdk/commit/1d6615c10d0ce13f1e7ff9831e209e4307f1b9e3))

# [0.1.0](https://github.com/Basis-Theory/python-sdk/compare/v0.0.1...v0.1.0) (2024-10-31)


### Bug Fixes

* Downgrade node to 18 ([#11](https://github.com/Basis-Theory/python-sdk/issues/11)) ([96ef39f](https://github.com/Basis-Theory/python-sdk/commit/96ef39f49dcc990a9312d7026c6e0a0436830f58))
* Release fixes ([#8](https://github.com/Basis-Theory/python-sdk/issues/8)) ([f5beb7c](https://github.com/Basis-Theory/python-sdk/commit/f5beb7c5ca76a2e6b4e3bde4f806151d4c3fc84b))
* Upgrade everything ([#13](https://github.com/Basis-Theory/python-sdk/issues/13)) ([dcc5426](https://github.com/Basis-Theory/python-sdk/commit/dcc542688733b2c14b93ca2f56d72e8a598b56a4))
* Upgrade node ([#10](https://github.com/Basis-Theory/python-sdk/issues/10)) ([2afd85f](https://github.com/Basis-Theory/python-sdk/commit/2afd85febd1528e48798c8ef214fbd6639574e21))
* Upgrade semantic release ([#12](https://github.com/Basis-Theory/python-sdk/issues/12)) ([d65b55e](https://github.com/Basis-Theory/python-sdk/commit/d65b55e37140f75dd9456fecc002695e711197bd))
* Upgrade semantic-release-pypi ([#9](https://github.com/Basis-Theory/python-sdk/issues/9)) ([f61a944](https://github.com/Basis-Theory/python-sdk/commit/f61a944d66908c532dd2ff95d58707d77587a76e))


### Features

* Add release files ([#6](https://github.com/Basis-Theory/python-sdk/issues/6)) ([3d6fdf7](https://github.com/Basis-Theory/python-sdk/commit/3d6fdf7d4c41fcbc01cbabdebfcb9db64aef99ec))
