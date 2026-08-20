from pydantic import BaseModel, HttpUrl
 
 
class URLCreateRequest(BaseModel):
    """
    What the CLIENT sends us in a POST /shorten request.
    HttpUrl automatically rejects anything that isn't a valid URL shape
    -- e.g. "not-a-url" gets bounced before our code even runs.
    """
    url: HttpUrl
 
 
class URLResponse(BaseModel):
    """
    What WE send back after shortening a URL.
    """
    original_url: str
    short_code: str
    short_url: str
 
    class Config:
        from_attributes = True  # lets this be built directly from a URL db object
 