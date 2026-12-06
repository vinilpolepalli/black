# `async with` and `async for` statements with `# fmt: skip` on the opening
# bracket of their header stay intact when any individual line is selected via
# `--line-ranges`.
x = 1


async with (  # fmt: skip
    open("f") as f
):
    pass


async def f():
    async with (  # fmt: skip
        open("f") as f
    ):
        pass

    async for x in (  # fmt: skip
        items
    ):
        pass


y = 2
