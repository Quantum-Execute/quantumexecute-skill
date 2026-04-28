"""Shared helper: create User client from environment variables only."""
import os

def get_client():
    from qe.user import User as Client
    key = os.environ.get("QE_API_KEY")
    secret = os.environ.get("QE_API_SECRET")
    base_url = os.environ.get("QE_BASE_URL")
    if not key or not secret:
        raise ValueError("请设置环境变量 QE_API_KEY 和 QE_API_SECRET")
    if base_url:
        try:
            return Client(key, secret, base_url=base_url)
        except TypeError:
            return Client(key, secret, base_url)
    return Client(key, secret)
