# pyright: reportMissingTypeStubs=false, reportWildcardImportFromLibrary=false, reportUnknownVariableType=false, reportUnknownMemberType=false, reportUnknownArgumentType=false, reportUnknownParameterType=false, reportUnknownLambdaType=false, reportUntypedFunctionDecorator=false
from fasthtml.common import *

(
    app,
    rt,
) = fast_app(secret_key="change-me-in-production")


@rt("/")
def get(session):
    count = session.get("count", 0)
    return Div(
        P(
            "Hello World ! ! !",
        ),
        P(
            f"Count: {count}",
            hx_get="/increment"
        ),
        # hx_get="/change",
    )


@rt("/change")
def change():
    return P(
        "Foo Bar Cat",
    )

@rt("/increment")
def increment(session):
    session["count"] = session.get("count", 0) + 1
    return P(
        f"Count: {session['count']}",
    )

serve()
