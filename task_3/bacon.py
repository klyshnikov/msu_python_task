import json
import math
import tkinter as tk
from tkinter import filedialog, ttk

actors = {}
film_to_actors = {}


def bfs(actor):
    visited_actors = {actor}
    last_films = {}
    queue = [(actor, 0)]

    while queue:
        actor, distance = queue.pop(0)

        if actor == "Kevin Bacon":
            return distance, last_films

        for film in actors[actor]:
            t = (film["title"], film["airdate"])

            for neigh_actor in film_to_actors[t]:
                if neigh_actor not in visited_actors:
                    visited_actors.add(neigh_actor)
                    last_films[neigh_actor] = (actor, t)
                    queue.append((neigh_actor, distance + 1))

    return -1, last_films


# загружаем json файл и заполняем actors, film_to_actors, actor_list
def load_data():
    filename = filedialog.askopenfilename()
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    actors.clear()
    film_to_actors.clear()

    for k in data:
        actors[k] = data[k]

    for k in actors:
        for film in actors[k]:
            t = (film["title"], film["airdate"])
            if t not in film_to_actors:
                film_to_actors[t] = [k]
            else:
                film_to_actors[t].append(k)

    # values - варианты, которые будут в выпадающем списке
    actor_list["values"] = list(actors.keys())
    # Выбираем пункт с индексом 0 (Кевин)
    actor_list.current(0)
    show_actor()


def draw_graph(path):
    canvas.delete("all")
    actors_to_position = {}

    for i, actor in enumerate(actors):
        angle = 2 * math.pi * i / len(actors)
        x = 440 + 290 * math.cos(angle)
        y = 250 + 185 * math.sin(angle)
        actors_to_position[actor] = (x, y)

    # Соединяем актеров, которые снялись в одном фильме
    edges = set()
    for film in film_to_actors:
        names = film_to_actors[film]
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                if names[i] != names[j]:
                    edge = tuple(sorted([names[i], names[j]]))
                    edges.add(edge)

    for actor_1, actor_2 in edges:
        x1, y1 = actors_to_position[actor_1]
        x2, y2 = actors_to_position[actor_2]
        canvas.create_line(x1, y1, x2, y2, fill="gray", width=2)

    # Поверх графа рисуем путь красным
    path_actors = set()
    for actor_1, actor_2, film in path:
        x1, y1 = actors_to_position[actor_1]
        x2, y2 = actors_to_position[actor_2]
        canvas.create_line(x1, y1, x2, y2, fill="red", width=4)
        path_actors.add(actor_1)
        path_actors.add(actor_2)

    for actor in actors:
        x, y = actors_to_position[actor]
        color = "lightblue"

        if actor in path_actors or actor == actor_list.get():
            color = "orange"

        canvas.create_oval(x - 12, y - 12, x + 12, y + 12, fill=color)
        canvas.create_text(x, y + 28, text=actor)


def show_actor(event=None):
    actor = actor_list.get()
    number, last_films = bfs(actor)

    text_path_result.delete("1.0", tk.END)
    path = []

    if number == -1:
        text_path_result.insert(tk.END, "В этом файле нет пути от " + actor + " до Kevin Bacon.")
    else:
        current = "Kevin Bacon"

        while current != actor:
            previous, film = last_films[current]
            path.append((previous, current, film))
            current = previous

        path.reverse()

        text_path_result.insert(tk.END, actor + ": число Бейкона = " + str(number) + "\n")
        for actor_left, actor_right, film in path:
            title, airdate = film
            text_path_result.insert(tk.END, actor_left + " -> " + actor_right + ": " + title + " (" + airdate + ")\n")

    draw_graph(path)


window = tk.Tk()

tk.Button(window, text="Load", command=load_data).pack(pady=5)

tk.Label(window, text="Актёр:").pack()

actor_list = ttk.Combobox(window, state="readonly", width=35)
actor_list.pack(pady=5)
actor_list.bind("<<ComboboxSelected>>", show_actor)

text_path_result = tk.Text(window, width=100, height=8)
text_path_result.pack(padx=10, pady=5)

canvas = tk.Canvas(window, width=880, height=500, bg="white")
canvas.pack(padx=10, pady=10)

window.mainloop()
