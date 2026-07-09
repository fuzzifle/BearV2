import os

from config import MARS_MEMORY_FOLDER



def ensure_memory_folder():

    os.makedirs(
        MARS_MEMORY_FOLDER,
        exist_ok=True
    )



def get_memory_path(filename):

    ensure_memory_folder()

    return os.path.join(
        MARS_MEMORY_FOLDER,
        filename
    )



def read_note(filename):

    path = get_memory_path(filename)

    if not os.path.exists(path):
        return ""

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()



def write_note(filename, content):

    path = get_memory_path(filename)

    folder = os.path.dirname(path)

    os.makedirs(
        folder,
        exist_ok=True
    )


    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(content)



def append_note(filename, content):

    path = get_memory_path(filename)

    folder = os.path.dirname(path)

    os.makedirs(
        folder,
        exist_ok=True
    )


    with open(
        path,
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            "\n\n" + content
        )



def create_memory_node(
    name,
    category,
    content
):

    safe_name = name.replace(
        "/",
        "-"
    )


    folders = {

        "person": "People",
        "project": "Projects",
        "hardware": "Hardware",
        "concept": "Concepts",
        "idea": "Ideas",
        "topic": "Topics"

    }


    folder = folders.get(
        category.lower(),
        "Concepts"
    )


    filename = os.path.join(
        folder,
        safe_name + ".md"
    )


    existing = read_note(filename)


    if not existing:

        write_note(
            filename,
            f"""# {name}

Type:
{category}


{content}

"""
        )

    else:

        append_note(

            filename,

            content

        )