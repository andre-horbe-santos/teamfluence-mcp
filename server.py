#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "mcp>=1.0.0",
#   "httpx>=0.27.0",
# ]
# ///

import os
import httpx
import json
from mcp.server.fastmcp import FastMCP

API_KEY = os.environ["TEAMFLUENCE_API_KEY"]
PROFILE_ID = os.environ["TEAMFLUENCE_PROFILE_ID"]
BASE_URL = "https://api.teamfluence.app/external"

mcp = FastMCP("teamfluence")

def _headers():
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

def _get(path: str, params: dict = None) -> dict:
    url = f"{BASE_URL}/{path}"
    r = httpx.get(url, headers=_headers(), params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def _post(path: str, body: dict) -> dict:
    url = f"{BASE_URL}/{path}"
    r = httpx.post(url, headers=_headers(), json=body, timeout=30)
    r.raise_for_status()
    return r.json()

def _put(path: str, body: dict) -> dict:
    url = f"{BASE_URL}/{path}"
    r = httpx.put(url, headers=_headers(), json=body, timeout=30)
    r.raise_for_status()
    return r.json()

def _patch(path: str, body: dict) -> dict:
    url = f"{BASE_URL}/{path}"
    r = httpx.patch(url, headers=_headers(), json=body, timeout=30)
    r.raise_for_status()
    return r.json()


@mcp.tool()
def teamfluence_get_feed_posts() -> str:
    """Fetch team LinkedIn feed posts from the last 7 days."""
    result = _get(f"{PROFILE_ID}/posts")
    return json.dumps(result)


@mcp.tool()
def teamfluence_get_post(post_id: str = None, activity_urn: str = None) -> str:
    """Fetch a specific LinkedIn post by post_id or activity_urn (provide at least one)."""
    body = {}
    if post_id:
        body["post_id"] = post_id
    if activity_urn:
        body["activity_urn"] = activity_urn
    if not body:
        return json.dumps({"error": "Provide post_id or activity_urn"})
    result = _post(f"{PROFILE_ID}/posts/retrieve", body)
    return json.dumps(result)


@mcp.tool()
def teamfluence_update_lead_status(lead_id: str, action: str) -> str:
    """Activate or discard a lead. action must be 'activate' or 'discard'."""
    result = _put(f"{PROFILE_ID}/leads/{lead_id}/status", {"action": action})
    return json.dumps(result)


@mcp.tool()
def teamfluence_set_lead_crm_id(lead_id: str, crm_id: str, crm_meta: str = None) -> str:
    """Set the CRM ID (and optional metadata) on a Teamfluence lead."""
    body = {"crm_id": crm_id}
    if crm_meta:
        body["crm_meta"] = crm_meta
    result = _patch(f"{PROFILE_ID}/leads/{lead_id}", body)
    return json.dumps(result)


@mcp.tool()
def teamfluence_add_to_campaign(
    campaign_id: str,
    username: str,
    first_name: str = None,
    last_name: str = None,
    crm_id: str = None,
    email: str = None,
) -> str:
    """Add a LinkedIn profile to an existing Teamfluence campaign."""
    body = {"campaign_id": campaign_id, "username": username}
    if first_name:
        body["first_name"] = first_name
    if last_name:
        body["last_name"] = last_name
    if crm_id:
        body["crm_id"] = crm_id
    if email:
        body["email"] = email
    result = _put(f"profile/{PROFILE_ID}/connect/campaigns", body)
    return json.dumps(result)


@mcp.tool()
def teamfluence_check_connection(team_member_urn: str, target_urn: str) -> str:
    """Check if a team member is a 1st-degree LinkedIn connection with a target profile."""
    body = {"team_member_urn": team_member_urn, "target_urn": target_urn}
    result = _post(f"{PROFILE_ID}/members/connection", body)
    return json.dumps(result)


@mcp.tool()
def teamfluence_get_company_leads(
    website_url: str = None,
    linkedin_url: str = None,
    linkedin_slug: str = None,
) -> str:
    """Fetch all Teamfluence leads associated with a company (provide at least one identifier)."""
    body = {}
    if website_url:
        body["website_url"] = website_url
    if linkedin_url:
        body["linkedin_url"] = linkedin_url
    if linkedin_slug:
        body["linkedin_slug"] = linkedin_slug
    if not body:
        return json.dumps({"error": "Provide website_url, linkedin_url, or linkedin_slug"})
    result = _post(f"{PROFILE_ID}/company/leads", body)
    return json.dumps(result)


@mcp.tool()
def teamfluence_get_post_leads(activity_id: str, qualified_only: bool = False) -> str:
    """Fetch leads who engaged with a specific LinkedIn post (by activity ID)."""
    params = {"qualified_only": str(qualified_only).lower()}
    result = _get(f"{PROFILE_ID}/activity/{activity_id}/leads", params=params)
    return json.dumps(result)


if __name__ == "__main__":
    mcp.run()
