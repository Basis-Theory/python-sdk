import os
import time
import uuid

import pytest

from basis_theory import BasisTheory, ConflictError, NotFoundError, UnprocessableEntityError


def safe_delete(delete_fn, resource_id):
    try:
        delete_fn(id=resource_id)
    except NotFoundError:
        pass
    except Exception as e:
        print(f"Best-effort cleanup failed for {resource_id}: {e}")


@pytest.fixture
def cleanup():
    """Tracks created resources and deletes them after the test, even on failure.

    Resources are torn down in reverse registration order, so a proxy or reactor
    registered after its backing application is deleted before that application.
    Each delete is best-effort: a failure neither blocks the other deletes nor
    masks the test's original error.
    """
    registered = []

    def register(delete_fn, resource_id):
        registered.append((delete_fn, resource_id))

    yield register

    for delete_fn, resource_id in reversed(registered):
        safe_delete(delete_fn, resource_id)


def test_should_get_self() -> None:
    client = new_management_client()
    actual = client.tenants.self_.get()
    assert actual.name == 'SDK Integration Tests'

def test_proxy_lifecycle(cleanup) -> None:
    client = new_management_client()
    application_id = create_application(client)
    cleanup(client.applications.delete, application_id)
    proxy = client.proxies.create(
        name="(Deletable) python-SDK-" + str(uuid.uuid4()),
        destination_url = "https://example.com/api",
        request_transform = {
            "code": """
                module.exports = async function (req) {
                  // Do something with req.configuration.SERVICE_API_KEY 
    
                  return {
                    headers: req.args.headers,
                    body: req.args.body
                  };
                };
            """
        },
        response_transform = {
            "code": """
                module.exports = async function (req) {
                  // Do something with 'req.configuration.SERVICE_API_KEY'
    
                  return {
                    headers: req.args.headers,
                    body: req.args.body
                  };
                };
            """
        },
        configuration = {
            "SERVICE_API_KEY": "key_abcd134"
        },
        application = {
            "id": application_id
        },
        require_auth = True
    )
    proxy_id = proxy.id;
    cleanup(client.proxies.delete, proxy_id)

    updated_proxy = client.proxies.update(
        id=proxy_id,
        name="(Deletable) python-SDK-" + str(uuid.uuid4()),
        destination_url="https://example.com/api",
        request_transform={
            "code": """
                    module.exports = async function (req) {
                      // Do something with req.configuration.SERVICE_API_KEY 

                      return {
                        headers: req.args.headers,
                        body: req.args.body
                      };
                    };
                """
        },
        response_transform={
            "code": """
                    module.exports = async function (req) {
                      // Do something with 'req.configuration.SERVICE_API_KEY'

                      return {
                        headers: req.args.headers,
                        body: req.args.body
                      };
                    };
                """
        },
        configuration={
            "SERVICE_API_KEY": "key_abcd134"
        },
        application={
            "id": application_id
        },
        require_auth=True
    )
    assert updated_proxy.id == proxy_id

    client.proxies.patch(
        id=proxy_id,
        name="(Deletable) python-SDK-" + str(uuid.uuid4()),
        destination_url="https://example.com/api",
        configuration={
            "SERVICE_API_KEY": "key_abcd134"
        }
    )

def test_should_create_token_intent() -> None:
    client = new_private_client()
    tokenIntent = client.token_intents.create(
        type="card",
        data={
            "number": '4242424242424242',
            "expiration_month": 12,
            "expiration_year": 2025,
            "cvc": '123'
        }
    )
    assert is_guid(tokenIntent.id)


def test_should_create_update_patch_reactors(cleanup) -> None:
    management_client = new_management_client()
    application_id = create_application(management_client)
    cleanup(management_client.applications.delete, application_id)
    reactor = management_client.reactors.create(
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        code="""module.exports = async function (req) {
            // Do something with req.configuration.SERVICE_API_KEY
            return {
                raw: {
                    foo: "bar"
                }
            };
        };""",
        configuration={
            "SERVICE_API_KEY": "key_abcd1234"
        },
        application={
            "id": application_id
        }
    )
    reactor_id = reactor.id
    assert reactor_id is not None
    cleanup(management_client.reactors.delete, reactor_id)

    reactor_update = management_client.reactors.update(
        id = reactor_id,
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        code="""module.exports = async function (req) {
          // Do something with req.configuration.SERVICE_API_KEY
        
          return {
            raw: {
              foo: "bar",
              update: "updated"
            }
          };
        };""",
        configuration={
            "SERVICE_API_KEY": "key_abcd1234",
            "NEW_API_KEY": "key_new"
        },
        application={
            "id": application_id
        }
    )
    update_reactor_id = reactor_update.id
    assert update_reactor_id == reactor_id

    management_client.reactors.patch(
        id = reactor_id,
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        configuration={
            "SERVICE_API_KEY": "key_abcd1234"
        }
    )

    client = new_private_client()
    react_response = client.reactors.react(
        id=reactor_id,
        request={
            "args": {
                "foo": "bar"
            }
        }
    )
    assert react_response.raw['foo'] == "bar"

    react_async_response = client.reactors.react_async(
        id=reactor_id,
        request={
            "args": {
                "foo": "bar"
            }
        }
    )
    assert react_async_response.async_reactor_request_id is not None

    timeout = 30
    poll_interval = 1
    deadline = time.time() + timeout
    async_result = None
    while time.time() < deadline:
        try:
            async_result = client.reactors.results.get(
                id=reactor_id,
                request_id=react_async_response.async_reactor_request_id
            )
            break
        except NotFoundError:
            time.sleep(poll_interval)
    assert async_result is not None, "Async reactor invocation did not complete within 30 seconds"


def test_tokenize_basic() -> None:
    client = new_private_client()
    response = client.tokens.tokenize(
        request={
            "first_name": "John",
            "last_name": "Doe"
        }
    )
    assert is_guid(response["first_name"])
    assert is_guid(response["last_name"])

def test_tokenize_token() -> None:
    client = new_private_client()
    response = client.tokens.tokenize(
        request={
            "type": "token",
            "data": "Sensitive Value",
            "metadata": {
                "nonSensitive": "Non-Sensitive Value"
            },
            "search_indexes": [
                "{{ data }}"
            ],
            "fingerprint_expression": "{{ data }}"
        }
    )
    assert is_guid(response["id"])

def test_tokenize_card() -> None:
    client = new_private_client()
    response = client.tokens.tokenize(
        request={
            "type": "card",
            "data": {
                "number": "4242424242424242",
                "expiration_month": 12,
                "expiration_year": 2025,
                "cvc": "123"
            },
            "metadata": {
                "nonSensitive": "Non-Sensitive Value"
            }
        }
    )
    assert is_guid(response["id"])

def test_tokenize_array() -> None:
    client = new_private_client()
    response = client.tokens.tokenize(
        request=[
            "John",
            "Doe",
            {
                "type": "card",
                "data": {
                    "number": "4242424242424242",
                    "expiration_month": 12,
                    "expiration_year": 2025,
                    "cvc": "123"
                },
                "metadata": {
                    "nonSensitive": "Non-Sensitive Value"
                }
            },
            {
                "type": "token",
                "data": "Sensitive Value"
            }
        ]
    )
    assert is_guid(response[0])
    assert is_guid(response[1])
    assert is_guid(response[2]["id"])
    assert is_guid(response[3]["id"])

def test_tokenize_composite() -> None:
    client = new_private_client()
    response = client.tokens.tokenize(
        request={
            "first_name": "John",
            "last_name": "Doe",
            "primary_card": {
                "type": "card",
                "data": {
                    "number": "4242424242424242",
                    "expiration_month": 12,
                    "expiration_year": 2025,
                    "cvc": "123"
                }
            },
            "sensitive_tags": [
                "preferred",
                {
                    "type": "token",
                    "data": "vip"
                }
            ]
        }
    )
    assert is_guid(response["first_name"])
    assert is_guid(response["last_name"])
    assert is_guid(response["primary_card"]["id"])
    assert is_guid(response["sensitive_tags"][0])
    assert is_guid(response["sensitive_tags"][1]["id"])

def test_detokenize_single() -> None:
    client = new_private_client()
    token_id = create_token('4242424242424242', client)
    actual = client.tokens.detokenize(
        request={
            "card_number": "{{ " + token_id+ " | json: '$.number' }}"
        }
    )
    assert actual["card_number"] == "4242424242424242"

def test_detokenize_list() -> None:
    client = new_private_client()
    token_id_1 = create_token('4242424242424242', client)
    token_id_2 = create_token('4111111111111111', client)
    actual = client.tokens.detokenize(
        request={
            "tokens": [
                "{{ " + token_id_1 + "  }}",
                "{{ " + token_id_2 + "  }}",
            ]
        }
    )
    assert actual["tokens"][0]["number"] == '4242424242424242'
    assert actual["tokens"][1]["number"] == '4111111111111111'

def test_bank_account_verify() -> None:
    client = new_private_client()
    token = client.tokens.create(
        type="bank",
        data={
            "routing_number": "021000021",
            "account_number": "00001"
        }
    )
    actual = client.enrichments.bank_account_verify(
        token_id=token.id
    )
    assert actual.status == "enabled"

def test_should_support_token_lifecycle(cleanup) -> None:
    client = new_private_client()
    management_client = new_management_client()

    cardNumber = '6011000990139424'
    token_id = create_token(cardNumber, client)
    cleanup(client.tokens.delete, token_id)
    get_and_validate_card_number(cardNumber, client, token_id)

    updatedCardNumber = '4242424242424242'
    update_token(client, token_id, updatedCardNumber)
    get_and_validate_card_number(updatedCardNumber, client, token_id)

    application_id = create_application(management_client)
    cleanup(management_client.applications.delete, application_id)

    # Proxies
    proxy_id = create_proxy(application_id, management_client)
    cleanup(management_client.proxies.delete, proxy_id)

    # Reactors
    reactor_id = create_reactor(application_id, management_client)
    cleanup(management_client.reactors.delete, reactor_id)
    react(client, reactor_id)

    client.tokens.delete(id=token_id)
    try:
        client.tokens.get(id=token_id)
        assert False, "Token should no longer be retrievable"
    except NotFoundError:
        pass

def test_should_create_and_update_token(cleanup) -> None:
    client = new_private_client()
    data = "Sensitive Value " + str(uuid.uuid4())
    token = client.tokens.create(
        type="token",
        data=data,
        mask="{{ data | reveal_last: 4 }}",
        containers=["/general/high/"],
        metadata={
            "nonSensitiveField": "Non-Sensitive Value"
        },
        search_indexes=["{{ data }}", "{{ data | last4 }}"],
        fingerprint_expression="{{ data }}",
        deduplicate_token=False,
    )
    token_id = token.id
    assert token_id is not None
    cleanup(client.tokens.delete, token_id)

    updated_token = client.tokens.update(
        id=token_id,
        data=data,
        mask="{{ data | reveal_last: 4 }}",
        metadata={
            "nonSensitiveField": "Non-Sensitive Value"
        },
        search_indexes=["{{ data }}", "{{ data | last4 }}"],
        fingerprint_expression="{{ data }}",
    )
    assert updated_token.id == token_id

def test_should_deduplicate_token(cleanup) -> None:
    client = new_private_client()
    data = "Sensitive Value " + str(uuid.uuid4())

    def create_deduplicated_token():
        return client.tokens.create(
            type="token",
            data=data,
            fingerprint_expression="{{ data }}",
            deduplicate_token=True,
        )

    token = create_deduplicated_token()
    cleanup(client.tokens.delete, token.id)

    duplicate = create_deduplicated_token()
    assert duplicate.id == token.id

def test_should_support_idempotency_header(cleanup) -> None:
    # The SDK retries all 409s by default, which can hide the original conflict reason.
    client = BasisTheory(
        api_key=os.getenv('BT_PVT_API_KEY'),
        base_url=os.getenv('BT_API_URL'),
        max_retries=0,
    )
    idempotency_key = str(uuid.uuid4())
    card_number = '6011000990139424'
    changed_card_number = '4242424242424242'

    token_id = create_token(card_number, client, idempotency_key)
    cleanup(client.tokens.delete, token_id)

    for attempt in range(3):
        try:
            replay_id = create_token(card_number, client, idempotency_key)
            break
        except ConflictError as error:
            if error.body.title != "Idempotency Key Conflict" or attempt == 2:
                raise
            time.sleep(0.5 * 2**attempt)

    if replay_id != token_id:
        cleanup(client.tokens.delete, replay_id)
    assert replay_id == token_id

    with pytest.raises(ConflictError) as conflict:
        unexpected_id = create_token(changed_card_number, client, idempotency_key)
        if unexpected_id != token_id:
            cleanup(client.tokens.delete, unexpected_id)

    assert conflict.value.status_code == 409
    assert conflict.value.body.title == "Idempotency Key Reuse"

def test_should_support_correlation_id_header() -> None:
    client = BasisTheory(
        api_key=os.getenv('BT_MGT_API_KEY'),
        base_url=os.getenv('BT_API_URL'),
        correlation_id=str(uuid.uuid4())
    )

    actual = client.tenants.self_.get()
    assert actual.name == 'SDK Integration Tests'

def test_should_paginate_on_list_v2() -> None:
    client = new_private_client()
    page_size = 3

    tokens = client.tokens.list_v2(size=page_size)

    for count, token in enumerate(tokens, start=1):
        if count > page_size:
            break

    assert count > page_size

def test_should_manage_webhooks_lifecycle() -> None:
    client = new_management_client()

    url = 'https://echo.flock-dev.com/' + str(uuid.uuid4())
    webhook_id = create_webhook(client, url)
    get_and_validate_webhook_url(client, webhook_id, url)

    time.sleep(2) # Required to avoid error `The webhook subscription is undergoing another concurrent operation. Please wait a few seconds, then try again.`

    updated_url = 'https://echo.flock-dev.com/' + str(uuid.uuid4())
    update_webhook(client, webhook_id, updated_url)
    get_and_validate_webhook_url(client, webhook_id, updated_url)

    time.sleep(2)  # Required to avoid error `The webhook subscription is undergoing another concurrent operation. Please wait a few seconds, then try again.`

    client.webhooks.delete(id=webhook_id)

    # Does not currently work due to empty body on 404
    # Issue eng-7345
    # ensure_webhook_removed(client, webhook_id)


def test_should_support_google_pay() -> None:
    client = new_private_test_tenant_client()

    try:
        client.google_pay.create(
            google_payment_data={"signature":"MEQCIBnz8wKrUi3qrLSn6KSrTcNIo6YcOzrfre7X49S27MrKAiBMF70q7EHe0Bw8uva77pclggSiPMRTFRFl7TZILyACOQ\u003d\u003d","intermediateSigningKey":{"signedKey":"{\"keyValue\":\"MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEnK9rrDl5FJalSwcoZD3qB5EYcA/sYVTH2Nbh6y/EZArFvvBRQA1eI3BIv1iZeCkBLd/A2nU1ve7xENoPOfp7+Q\\u003d\\u003d\",\"keyExpiration\":\"1737724267469\"}","signatures":["MEQCIHugFzQtVBVNizwkMhG/POcZAmRRXyeiZpt3aFwBzt5cAiBSOY4pfT4tQGWzZjkldbYkpBwWGpSasxRmlt7XPNOaLQ\u003d\u003d"]},"protocolVersion":"ECv2","signedMessage":"{\"encryptedMessage\":\"XURDnvPAIhAKT9rARBV9RT0/yVTesT/w0UniXCJflwu2TkE54UnP7ZmWBo0gKjTJIU3j8D1Rntw2Ywr2UDLbZor+UoeZltzZOAv6iAR4MfvCLSzlh3HcjechwqZM8oxSF2iZoD2XrNqOgaYbOY1EaYoLx1JpftZDuTqSDLYa+szsoPjAUgzBO5TJZTDIa3zDNAdK3UtAPwutL1M4pTyuFhUKOC12J3RzZdaGFANbKSc8vdfqnR1hqsvsEt1sWPf2O3yty91klSA7FDckvwlKfRoNyQMDhaDkEvYUi75uxcjCRHE0Jjbj61bZriSTXiG2KWNF2OKpz7l61kgPJxCpK7A7TV3P4pBLwW7DYbRusO6FupLehxOZl9nBpVfApytCZGjaSXT7QfPpxdBv8j2VfKsodOf/dwv2Thrra9a6ZzFWsUz4l7Jbr4MCBLhXH4lSuxKrlA2Rf/CVPTgz8b88cYpEDZyqLJxDstwy74/Nl7Mjc4V7thzmdskAeYSuZXKXyyeo3BHqkguRkeagEwuHiZoem2V4W2qWOF8hYn14KY3cXXNcVA\\u003d\\u003d\",\"ephemeralPublicKey\":\"BHBDKlM3tik4o9leEkHu+875bHbORaCK7dDeXFCRmv4bzWJw/4bsvtBtaBH3SW5JXkE/6pkRYAtjFzQmHMRQYvc\\u003d\",\"tag\":\"Hle3Oafx5sfUc3U3sCQgV0tRPhCAvPlVLYiqvbPyTYY\\u003d\"}"}
        )
        assert False, "Should have thrown an error"
    except UnprocessableEntityError as e:
        assert any(
            msg in e.body.detail
            for msg in (
                "Failed to decrypt Google payment request",
                "Failed to process the Google Pay token",
            )
        ), "The error detail does not contain an expected Google Pay processing-failure message."


def test_documents_lifecycle() -> None:
    client = new_private_client()

    # Upload
    document_content = "This is a test document"
    document1 = client.documents.upload(
        document=("test_document.txt", document_content, "text/plain"),
        request={
            "metadata": {
                "description": "Test document",
                "source": "Python SDK test"
            }
        }
    )
    document_id = document1.id

    # GET info
    document = client.documents.get(id=document_id)
    assert document.id == document_id
    assert document.metadata is not None
    assert document.metadata.get("description") == "Test document"
    assert document.metadata.get("source") == "Python SDK test"
    assert document.content_type == "text/plain"

    # GET data
    get_and_validate_document_data(client, document_id, document_content)

    # DELETE
    client.documents.delete(id=document_id)
    ensure_document_removed(client, document_id)



def ensure_webhook_removed(client, webhook_id):
    try:
        client.webhooks.get(id=webhook_id)
        assert False, "Webhook should no longer be retrievable"
    except NotFoundError:
        pass


def update_webhook(client, webhook_id, updated_url):
    client.webhooks.update(
        id=webhook_id,
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        url=updated_url,
        events=['token.created', 'token.updated']
   )


def get_and_validate_webhook_url(client, webhook_id, url):
    webhook = client.webhooks.get(id=webhook_id)
    assert webhook.url == url


def create_webhook(client, url):
    webhook = client.webhooks.create(
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        url=url,
        events=['token.created']
    )
    webhook_id = webhook.id
    return webhook_id


def react(management_client, reactor_id):
    expected = {
        'key1': 'Key1-' + str(uuid.uuid4()),
        'key2': 'Key2-' + str(uuid.uuid4()),
    }
    x = management_client.reactors.react(
        id=reactor_id,
        request={"args": expected})
    assert x.raw['key1'] == expected['key1']
    assert x.raw['key2'] == expected['key2']


def create_reactor(application_id, management_client):
    reactor = management_client.reactors.create(
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        code='module.exports = function (req) {return {raw: req.args}}',
        application={
            "id": application_id
        }
    )
    reactor_id = reactor.id
    return reactor_id


def create_proxy(application_id, management_client):
    proxy = management_client.proxies.create(
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        destination_url='https://echo.basistheory.com/' + str(uuid.uuid4()),
        application={
            "id": application_id
        }
    )
    proxy_id = proxy.id
    return proxy_id


def create_application(management_client):
    application = management_client.applications.create(
        type='private',
        name='(Deletable) python-SDK-' + str(uuid.uuid4()),
        permissions=['token:use']
    )
    application_id = application.id
    return application_id


def update_token(client, token_id, updatedCardNumber):
    client.tokens.update(id=token_id, data={"number": updatedCardNumber})


def get_and_validate_card_number(cardNumber, client, token_id):
    token = client.tokens.get(token_id)
    assert token.data['number'] == cardNumber


def create_token(cardNumber, client, idempotency_key=None):
    token = client.tokens.create(
        type="card",
        data={
            "number": cardNumber,
            "expiration_month": 4,
            "expiration_year": 2025,
            "cvc": 123,
        },
        metadata={
            "customer_id": "3181"
        },
        search_indexes=["{{ data.expiration_month }}", "{{ data.number | last4 }}"],
        fingerprint_expression="{{ data.number }}",
        mask={
            "number": "{{ data.number, reveal_last: 4 }}",
            "cvc": "{{ data.cvc }}",
        },
        deduplicate_token=False,
        containers=["/pci/high/"],
        idempotency_key=idempotency_key
    )
    token_id = token.id
    assert token_id is not None
    return token_id


def new_management_client():
    return BasisTheory(
        api_key=os.getenv('BT_MGT_API_KEY'),
        base_url=os.getenv('BT_API_URL')
    )

def new_private_client():
    return BasisTheory(
        api_key=os.getenv('BT_PVT_API_KEY'),
        base_url=os.getenv('BT_API_URL')
    )

def new_private_test_tenant_client():
    return BasisTheory(
        api_key=os.getenv('BT_PVT_TEST_API_KEY'),
        base_url=os.getenv('BT_API_URL')
    )

def is_guid(value):
    try:
        uuid.UUID(str(value))
        return True
    except ValueError:
        return False

def test_should_support_client_encryption_key_lifecycle() -> None:
    client = new_management_client()

    # Create a new key
    key = client.keys.create()
    assert key.key_id is not None
    assert key.public_key_pem is not None

    # Retrieve the key
    retrieved_key = client.keys.get(id=key.key_id)
    assert retrieved_key.key_id == key.key_id
    assert retrieved_key.expires_at is not None

    # Delete the key
    client.keys.delete(id=key.key_id)

    # Verify key is deleted
    try:
        client.keys.get(id=key.key_id)
        assert False, "Should have raised a 404 for key not found"
    except NotFoundError:
        pass


def get_and_validate_document_data(client, document_id, expected_content):
    """Gets document data and validates its content."""
    data_bytes = b""
    for chunk in client.documents.data.get(document_id=document_id):
        data_bytes += chunk
    
    # Convert bytes to string for comparison
    data_content = data_bytes.decode('utf-8')
    assert data_content == expected_content


def ensure_document_removed(client, document_id):
    """Verifies that a document is deleted."""
    try:
        client.documents.get(id=document_id)
        assert False, "Document should no longer be retrievable"
    except NotFoundError:
        pass
