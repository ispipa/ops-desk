import httpx
import os
import logging
from typing import Optional, Dict, Any

from ..config import settings
from ..crud import models

# Configure logger
logger = logging.getLogger("integrations")
logger.setLevel(logging.INFO)

class IntegrationClient:
    """A unified HTTP client for all integrations."""
    
    def __init__(self, integration: models.Integration):
        self.base_url = str(integration.base_url)
        self.api_key = integration.api_key
        self.webhook_secret = integration.webhook_secret
        self.http_client = httpx.AsyncClient(
            timeout=settings.http_client_timeout,
            headers={"Authorization": f"Bearer {self.api_key}"},
        )
    
    async def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make a GET request to the integration."""
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            response = await self.http_client.get(url, params=params)
            response.raise_for_status()
            logger.info(f"GET {url} {response.status_code}")
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"GET request failed: {e}")
            raise
    
    async def post(self, path: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        """Make a POST request to the integration."""
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            response = await self.http_client.post(url, json=json_data)
            response.raise_for_status()
            logger.info(f"POST {url} {response.status_code}")
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"POST request failed: {e}")
            raise

    async def put(self, path: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        """Make a PUT request to the integration."""
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            response = await self.http_client.put(url, json=json_data)
            response.raise_for_status()
            logger.info(f"PUT {url} {response.status_code}")
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"PUT request failed: {e}")
            raise

    async def delete(self, path: str) -> None:
        """Make a DELETE request to the integration."""
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            response = await self.http_client.delete(url)
            response.raise_for_status()
            logger.info(f"DELETE {url} {response.status_code}")
        except httpx.HTTPError as e:
            logger.error(f"DELETE request failed: {e}")
            raise