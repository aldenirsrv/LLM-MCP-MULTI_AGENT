import hmac
import hashlib
import time
from fastapi import Header, HTTPException
from ..config import settings




SLACK_VERSION = "v0"




def verify_slack_signature(
body: bytes,
x_slack_signature: str = Header(alias="X-Slack-Signature"),
x_slack_request_timestamp: str = Header(alias="X-Slack-Request-Timestamp"),
) -> None:
    ts = int(x_slack_request_timestamp)
    if abs(time.time() - ts) > 60 * 5:
        raise HTTPException(status_code=400, detail="Stale Slack request")


    sig_basestring = f"{SLACK_VERSION}:{ts}:{body.decode()}".encode()
    computed = hmac.new(
    settings.SLACK_SIGNING_SECRET.encode(), sig_basestring, hashlib.sha256).hexdigest()


    expected_sig = f"{SLACK_VERSION}={computed}"
    if not hmac.compare_digest(expected_sig, x_slack_signature):
        raise HTTPException(status_code=401, detail="Invalid Slack signature")