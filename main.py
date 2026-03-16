# pyright: reportMissingTypeStubs=false, reportWildcardImportFromLibrary=false, reportUnknownVariableType=false, reportUnknownMemberType=false, reportUnknownArgumentType=false, reportUnknownParameterType=false, reportUnknownLambdaType=false, reportUntypedFunctionDecorator=false
from fasthtml.common import *

(
    app,
    rt,
) = fast_app()

count = 1

@rt("/")
def get():
    return Div(
        P(
            "Hello World ! ! !",
        ),
        P(
            f"""Count: {count}""",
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
def increment():
    global count
    count += 1
    return P(
        f"""Count: {count}""",
    )

serve()
