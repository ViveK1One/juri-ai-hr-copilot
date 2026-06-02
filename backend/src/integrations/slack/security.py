import hashlib
import hmac
import time


def verify_slack_signature(signing_secret: str, timestamp: str, signature: str, raw_body: bytes) -> bool:
    if not signing_secret or not timestamp or not signature:
        return False
    now = int(time.time())
    if abs(now - int(timestamp)) > 300:
        return False
    base = f"v0:{timestamp}:{raw_body.decode('utf-8')}"
    computed = "v0=" + hmac.new(signing_secret.encode("utf-8"), base.encode("utf-8"), hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed, signature)
