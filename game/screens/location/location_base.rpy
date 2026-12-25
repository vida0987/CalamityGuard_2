init python:
    import math

    def get_map_edges():
        # Every link between two rooms, once. Data comes from each location's "navigation".
        edges = set()
        for location_id, location in LOCATION_REGISTRY.items():
            if "map_pos" not in location or not location_enabled(location_id):
                continue
            for destination in get_location_navigation(location_id):
                if "map_pos" in get_location(destination):
                    edges.add(tuple(sorted((location_id, destination))))
        return sorted(edges)

    def map_line(start, end, color, width):
        (x1, y1), (x2, y2) = start, end
        return Transform(
            Solid(color),
            xysize=(int(math.hypot(x2 - x1, y2 - y1)), width),
            rotate=math.degrees(math.atan2(y2 - y1, x2 - x1)),
            anchor=(0.5, 0.5),
            pos=((x1 + x2) // 2, (y1 + y2) // 2),
            subpixel=True,
        )

    def map_icon(name, color, size):
        return Transform("assets/images/ui/map/" + name + ".svg", xysize=(size, size), matrixcolor=TintMatrix(color))

# The school map. Rooms are placed by "map_pos", the centre of the button on a 1280x720 screen.
screen location_screen():
    tag option_window
    modal True
    zorder 150

    $ reachable = get_location_navigation()

    add "#0d0b12"
    if renpy.loadable("assets/images/ui/map/school_map.png"):
        add "assets/images/ui/map/school_map.png" xysize (1280, 720) fit "cover"

    # Links out of the current room are drawn last, so they stay on top.
    for first, second in sorted(get_map_edges(), key=lambda edge: current_location_id in edge):
        if current_location_id in (first, second):
            add map_line(get_location(first)["map_pos"], get_location(second)["map_pos"], "#1a141d", 9)
            add map_line(get_location(first)["map_pos"], get_location(second)["map_pos"], "#ffb27a", 4)
        else:
            add map_line(get_location(first)["map_pos"], get_location(second)["map_pos"], "#1a141d99", 4)

    for location_id, location in LOCATION_REGISTRY.items():
        if "map_pos" in location and location_enabled(location_id):
            use map_node(location_id, location, location_id == current_location_id, location_id in reachable)

    frame:
        xalign 0.5
        ypos 14
        background "#101820ee"
        padding (18, 7)
        text "Mỗi lần đi tốn 1 lượt, còn [get_remaining_rounds()] lượt" style "ui_body_text" size 17

    textbutton "×":
        align (0.985, 0.02)
        background "#101820ee"
        hover_background "#456078"
        padding (16, 4)
        text_size 30
        action Hide("location_screen")

    key "game_menu" action Hide("location_screen")

screen map_node(location_id, location, current, can_travel):
    $ disc_color = "#e8623f" if current else ("#24414d" if can_travel else "#2c2530")
    $ mark_color = "#ffffff" if current or can_travel else "#8d8290"

    button:
        pos location["map_pos"]
        anchor (110, 34)
        xysize (220, 100)
        padding (0, 0)
        background None
        focus_mask None
        sensitive can_travel
        action [Hide("location_screen"), Call("travel_to_location", location_id)]

        fixed:
            xysize (68, 68)
            xalign 0.5
            add map_icon("disc", disc_color, 68)
            if can_travel:
                add map_icon("disc", "#3f7486", 68) at map_hover
            add map_icon("ring", "#ffb27a" if current or can_travel else "#5b5060", 68)
            add map_icon(location.get("map_icon", "desk"), mark_color, 44) align (0.5, 0.5)

        frame:
            xalign 0.5
            ypos 70
            background "#101820dd"
            padding (8, 2)
            text location["name"] size 16 color mark_color layout "nobreak"

# Lights the button up under the mouse.
transform map_hover:
    alpha 0.0
    on hover, selected_hover:
        alpha 1.0
    on idle, selected_idle, insensitive:
        alpha 0.0
