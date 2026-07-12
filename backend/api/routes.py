from typing import Optional, Dict, Any, List

from fastapi import (
    APIRouter,
    HTTPException,
    Header,
    Depends,
    Body
)

# ============================================================
# Project Imports
# ============================================================

from backend.models.schemas import (
    ChatRequest,
    ChatResponse
)

from backend.services.rag_service import RAGService

from backend.database.database import (
    get_cursor,
    close_connection
)

from backend.auth.jwt_handler import (
    get_user_id
)


# ============================================================
# Router
# ============================================================

router = APIRouter(
    tags=["SevaSetu AI"]
)


# ============================================================
# Load RAG Service (Singleton)
# ============================================================

rag_service = RAGService()


# ============================================================
# Authentication Dependency
# ============================================================

def get_current_user(
    authorization: Optional[str] = Header(None)
) -> Optional[int]:
    """
    Extract user_id from JWT Bearer Token.

    Header Format:

        Authorization: Bearer <JWT_TOKEN>

    Returns:
        user_id if token is valid,
        otherwise None.
    """

    if authorization is None:
        return None

    parts = authorization.split()

    if len(parts) != 2:
        return None

    if parts[0].lower() != "bearer":
        return None

    token = parts[1]

    try:

        user_id = get_user_id(token)

        return user_id

    except Exception:

        return None
    
# ============================================================
# Part 2 : Basic Endpoints
# ============================================================




@router.get("/api")
def api_home():
    """
    API information.
    """

    return {
        "name": "SevaSetu AI API",
        "description": "AI-powered Government Scheme Assistant",
        "chat_endpoint": "/chat",
        "history_endpoint": "/history",
        "health_endpoint": "/health"
    }


@router.get("/health")
def health():
    """
    Health check endpoint.
    """

    return {
        "status": "healthy",
        "service": "SevaSetu AI",
        "rag_loaded": rag_service is not None
    }

# ============================================================
# Part 3 : Chat Endpoint
# ============================================================

@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(
    request: ChatRequest,
    user_id: Optional[int] = Depends(get_current_user)
):
    """
    Government Scheme Chat Endpoint
    """

    try:

        result = rag_service.ask(request.question)

        return ChatResponse(
            question=result.get("question", request.question),
            answer=result.get("answer", ""),
            sources=result.get("sources", []),
            mode=result.get("mode", "pdf"),
            external_links=result.get("external_links", [])
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
# ============================================================
# Part 4 : Chat History (Read)
# ============================================================

@router.get("/history")
def get_history(
    user_id: Optional[int] = Depends(get_current_user)
):
    """
    Return all chats for the logged-in user.
    """

    if user_id is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    try:

        conn, cursor = get_cursor()

        cursor.execute(
            """
            SELECT
                id,
                title,
                created_at
            FROM chats
            WHERE user_id=?
            ORDER BY created_at DESC
            """,
            (user_id,)
        )

        rows = cursor.fetchall()

        chats = []

        for row in rows:

            chats.append({

                "id": row["id"],

                "title": row["title"],

                "created_at": row["created_at"]

            })

        close_connection(conn)

        return {

            "success": True,

            "count": len(chats),

            "chats": chats

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================
# Get Single Chat
# ============================================================

@router.get("/history/{chat_id}")
def get_chat_history(
    chat_id: int,
    user_id: Optional[int] = Depends(get_current_user)
):
    """
    Return one complete conversation.
    """

    if user_id is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    try:

        conn, cursor = get_cursor()

        cursor.execute(

            """
            SELECT
                id,
                title,
                user_id,
                created_at
            FROM chats
            WHERE id=?
            """,

            (chat_id,)

        )

        chat = cursor.fetchone()

        if not chat:

            close_connection(conn)

            raise HTTPException(

                status_code=404,

                detail="Chat not found"

            )

        if chat["user_id"] != user_id:

            close_connection(conn)

            raise HTTPException(

                status_code=403,

                detail="Access denied"

            )

        cursor.execute(

            """
            SELECT
                id,
                role,
                content,
                created_at
            FROM messages
            WHERE chat_id=?
            ORDER BY created_at ASC
            """,

            (chat_id,)

        )

        rows = cursor.fetchall()

        messages = []

        for row in rows:

            messages.append({

                "id": row["id"],

                "role": row["role"],

                "content": row["content"],

                "created_at": row["created_at"]

            })

        close_connection(conn)

        return {

            "success": True,

            "chat": {

                "id": chat["id"],

                "title": chat["title"],

                "created_at": chat["created_at"],

                "messages": messages

            }

        }

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )
    
# ============================================================
# Part 5 : Create / Save Chat
# ============================================================

@router.post("/history")
def save_chat_history(
    payload: Dict[str, Any] = Body(...),
    user_id: Optional[int] = Depends(get_current_user)
):
    """
    Create a new chat or append messages to an existing chat.
    """

    if user_id is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    try:

        conn, cursor = get_cursor()

        chat_id = payload.get("chat_id")
        title = payload.get("title", "New Chat")
        messages = payload.get("messages", [])

        # --------------------------------------------
        # Create new chat
        # --------------------------------------------

        if chat_id is None:

            cursor.execute(
                """
                INSERT INTO chats(title, user_id)
                VALUES(?,?)
                """,
                (title, user_id)
            )

            chat_id = cursor.lastrowid

        else:

            cursor.execute(
                "SELECT user_id FROM chats WHERE id=?",
                (chat_id,)
            )

            row = cursor.fetchone()

            if not row:

                close_connection(conn)

                raise HTTPException(
                    status_code=404,
                    detail="Chat not found"
                )

            if row["user_id"] != user_id:

                close_connection(conn)

                raise HTTPException(
                    status_code=403,
                    detail="Access denied"
                )

        # --------------------------------------------
        # Save Messages
        # --------------------------------------------

        for message in messages:

            cursor.execute(

                """
                INSERT INTO messages(
                    chat_id,
                    role,
                    content
                )
                VALUES(?,?,?)
                """,

                (
                    chat_id,
                    message["role"],
                    message["content"]
                )

            )

        conn.commit()

        close_connection(conn)

        return {

            "success": True,

            "chat_id": chat_id,

            "title": title

        }

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
# ============================================================
# Part 6 : Rename Chat
# ============================================================

@router.put("/history/{chat_id}")
def rename_chat(

    chat_id: int,

    payload: Dict[str, Any] = Body(...),

    user_id: Optional[int] = Depends(get_current_user)

):

    if user_id is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    title = payload.get("title")

    if not title:

        raise HTTPException(
            status_code=400,
            detail="Title is required"
        )

    try:

        conn, cursor = get_cursor()

        cursor.execute(

            """
            UPDATE chats
            SET title=?
            WHERE id=? AND user_id=?
            """,

            (
                title,
                chat_id,
                user_id
            )

        )

        conn.commit()

        close_connection(conn)

        return {

            "success": True,

            "title": title

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
# ============================================================
# Part 7 : Delete Chat
# ============================================================

@router.delete("/history/{chat_id}")
def delete_chat(

    chat_id: int,

    user_id: Optional[int] = Depends(get_current_user)

):

    if user_id is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    try:

        conn, cursor = get_cursor()

        cursor.execute(

            """
            SELECT user_id
            FROM chats
            WHERE id=?
            """,

            (chat_id,)

        )

        row = cursor.fetchone()

        if not row:

            close_connection(conn)

            raise HTTPException(
                status_code=404,
                detail="Chat not found"
            )

        if row["user_id"] != user_id:

            close_connection(conn)

            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        cursor.execute(

            """
            DELETE FROM messages
            WHERE chat_id=?
            """,

            (chat_id,)

        )

        cursor.execute(

            """
            DELETE FROM chats
            WHERE id=?
            """,

            (chat_id,)

        )

        conn.commit()

        close_connection(conn)

        return {

            "success": True,

            "deleted": True

        }

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )