init -10 python:
    def register_npc(npc_id, data):
        npc_data = dict(data)
        npc_data["type"] = "npc"
        return register_character(npc_id, npc_data)

    def get_npc(npc_id):
        npc = get_character(npc_id)
        if npc is not None and npc["type"] == "npc":
            return npc
        return None

    def get_npc_image(npc_id):
        npc = get_npc(npc_id)
        if npc is None:
            return None

        image_path = npc.get("image")
        if image_path and renpy.loadable(image_path):
            return image_path
        return None

    def get_npc_interactions(npc_id):
        npc = get_npc(npc_id)
        if npc is None:
            return []
        return npc.get("interactions", [])
