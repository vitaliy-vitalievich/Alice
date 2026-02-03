from typing import Any, Optional

from fastapi import FastAPI
from pydantic import BaseModel
from alice_utils import get_time_period
from alice_scenarios import SCENARIOS

app = FastAPI()


class AliceRequest(BaseModel):
    command: str


class AliceSession(BaseModel):
    new: bool


class AliceState(BaseModel):
    session: Optional[dict[str, Any]] = None


class AliceBody(BaseModel):
    request: AliceRequest
    session: AliceSession
    state: Optional[AliceState] = None


KNOWN_USER = "виталик"
YES = ("да", "ага", "конечно", "давай")
NO = ("нет", "неа", "не нужно")


@app.get("/")
async def root():
    """Health check для Render и мониторинга."""
    return {"status": "ok", "service": "alice-skill"}


@app.post("/")
async def handler(body: AliceBody):
    command = body.request.command.lower()
    is_new = body.session.new
    session_state = (body.state.session if body.state else {}) or {}

    if is_new:
        if KNOWN_USER in command:
            period = get_time_period()
            scenario = SCENARIOS[period]

            if scenario["track"] is None:
                return reply(scenario["text"], True)

            return reply(
                f"Привет, Виталик! {scenario['text']}",
                False,
                {
                    "step": "waiting_yes_no",
                    "track": scenario["track"]
                }
            )

        return reply(
            "Привет, загадочный незнакомец, как тебя зовут?",
            False,
            {"step": "waiting_name"}
        )

    if session_state.get("step") == "waiting_name":
        name = command.capitalize()
        return reply(
            f"Приятно познакомиться, {name}",
            True
        )

    if session_state.get("step") == "waiting_yes_no":
        if any(word in command for word in YES):
            return reply(
                f"Включаю {session_state['track']} 🎵",
                True
            )
        if any(word in command for word in NO):
            return reply("Хорошо, молчу", True)

        return reply("Не поняла, это да или нет?", False, session_state)

    return reply("Что-то пошло не так, давай сначала", True)


def reply(text, end_session, session_state=None):
    response = {
        "response": {
            "text": text,
            "end_session": end_session
        },
        "version": "1.0"
    }

    if session_state:
        response["session_state"] = session_state

    return response
