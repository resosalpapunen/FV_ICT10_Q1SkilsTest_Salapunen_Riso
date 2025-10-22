from pyscript import document

def display_info(event=None):
    name = document.getElementById("name").value.strip()
    address = document.getElementById("address").value.strip()
    contact = document.getElementById("contact").value.strip()

    # Get checked menu items
    # made with Co Pilot
    items = []
    if document.getElementById("section1").value:
        items.append("Strawberry Shortcake")
    if document.getElementById("section2").value:
        items.append("Cheesecake Slice")
    if document.getElementById("section3").value:
        items.append("Carrotcake")
    if document.getElementById("section4").value:
        items.append("Blueberry Pie")
    if document.getElementById("section5").value:
        items.append("Apple Pie")

    if not name or not address or not contact:
        message = "Please complete all fields before submitting."
    elif not items:
        message = "Please select at least one menu item."
    else:
        menu_list = ", ".join(items)
        message = (
            f"Order for: {name}\n"
            f"Address: {address}\n"
            f"Contact Number: {contact}\n"
            f"Selected Items: {menu_list}\n"
        )
    document.getElementById("output").innerText = message

    