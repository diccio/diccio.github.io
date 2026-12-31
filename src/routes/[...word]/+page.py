import diccio

__js__ = {"@sveltejs/kit": ["redirect"]}

# The words are written at build with their article (vite.config.js lists them), those past the
# budget drawn in the browser by the shared page
prerender = "auto"


async def load(event):
    answer = await diccio.find(diccio.asked(event["js"].url))
    if answer.get("go"):
        redirect(307, diccio.href(answer["go"], answer.get("form"), answer.get("variant")))
    return answer
