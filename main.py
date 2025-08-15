from dotenv import load_dotenv
from agents import (
    Agent, Runner,
    RunContextWrapper,
    enable_verbose_stdout_logging,
    InputGuardrailTripwireTriggered,
    ModelSettings
)
import rich

from input_guardrails import input_guardrail_func
from my_tool import UserContext, check_availability, get_library_timings, search_books

load_dotenv()
# enable_verbose_stdout_logging()

# -------------dynamic instruction function-------------
def dynamic_instructions(ctx:RunContextWrapper[UserContext], agent:Agent):
    """
    Dynamically generate instructions based on user context.
    """
    user = ctx.context
    if user.member_id:
        return f"Hello {user.name}, how can I assist you today? You are a member with ID {user.member_id}."
    else:
        return f"Hello {user.name}, how can I assist you today? You are not a registered member, so some features may be limited."

# -------------User input-------------

user_name= input("\nEnter your name: ")
user_id= input("\nEnter your member_ID: ")
user_info = UserContext(name=user_name, member_id=user_id)




# --------------- Library Agent---------------------
library_agent = Agent(
    name = "Library Agent",
    instructions = dynamic_instructions,
    tools = [search_books, check_availability, get_library_timings],
    input_guardrails=[input_guardrail_func],
    model_settings=ModelSettings(
        model="gpt-4.1-mini",
        temperature=0.6,
        max_tokens=500,
        top_p=0.9,
        parallel_tool_calls=True
        
    )
)


# ---------- Show welcome message & library timings ----------
print("\n📚 Welcome to the Library System 📚")
timing_result = Runner.run_sync(library_agent, "What are the library timings?", context=user_info)
rich.print(f"[bold green]Library Timings:[/bold green] {timing_result.final_output}")



#  ------------main loop -----
while True:
    choice = input("\n Do you want to continue? (yes/no)").strip().lower()
    if choice != "yes":
        rich.print("\n[bold yellow]Thank you for visiting the library. Goodbye! [/bold yellow]")
        break

    # sh0w dynamic instruction
    print("-" * 40)
    instruction_text = dynamic_instructions(RunContextWrapper(context=user_info), library_agent)
    rich.print(f"[bold cyan] {instruction_text} [/bold cyan]")
    print("-" * 40)

    # Add mode
    mode = input("\nChoose query mode:\n1 - Predefined queries\n2 - Ask your own\nEnter choice: ").strip()

    if mode == "1":
        # user Query
        queries = [
        "Search for Harry Potter, Check availability for Harry Potter",
        "Search for Bukhari Shareef?",
        "What's the weather today?"
        ]
    elif mode == "2":
        user_query = input("\nEnter your Query: ")
        queries= [user_query]
        
    else:
        rich.print("[bold red]Invalid choice. Please try again.[/bold red]")
        continue
    
    # Loop through queries with error handling
    for q in queries:
        try:
            result = Runner.run_sync(library_agent, q ,context=user_info)
            
            print( "-" * 40 + "\n")
            rich.print(f"[bold blue]User:[/bold blue] {q}")
            rich.print(f"[bold green]Assistant:[/bold green] {result.final_output}")
            print("-" * 40 + "\n")

        except InputGuardrailTripwireTriggered as e:
            rich.print(f"[bold red]Error processing query '{q}':[/bold red] {e}")



        