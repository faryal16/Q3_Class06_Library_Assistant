from agents import(
    Agent, Runner, RunContextWrapper,
    TResponseInputItem,
    GuardrailFunctionOutput,
    input_guardrail
)
from pydantic import BaseModel

class Library(BaseModel):
    is_not_library_related : bool
    reasoning : str


input_guard = Agent(
    name= "Input Guardrail Agent",
    instructions=(
        "Decide if the question is library-related. "
        "Respond as JSON with keys: is_not_library_related (bool), reasoning (string)."
    ),
    model="gpt-4.1-mini",
    output_type=Library
)

@input_guardrail
async def input_guardrail_func(
    ctx:RunContextWrapper[Library],
    agent: Agent,
    input:str | list[TResponseInputItem]
) -> GuardrailFunctionOutput :
    # print(f"Guardrail checking query: {input}")
    result = await Runner.run(input_guard, input, context=ctx.context)
    
    return GuardrailFunctionOutput(
        output_info= result.final_output,
        tripwire_triggered= result.final_output.is_not_library_related
    )