from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom


mxfile = Element('mxfile', host='app.diagrams.net')
diagram = SubElement(mxfile, 'diagram', name='Система турнірів')

root = SubElement(diagram, 'mxGraphModel')
root_node = SubElement(root, 'root')


ids = {}

def create_node(id, label, x, y, color="#dae8fc"):
    cell = SubElement(root_node, 'mxCell', id=id, value=label,
                      style=f"rounded=1;whiteSpace=wrap;html=1;fillColor={color};", vertex="1", parent="1")
    geo = SubElement(cell, 'mxGeometry', x=str(x), y=str(y), width="120", height="60", as_="geometry")
    ids[label] = id

def connect(src, dst):
    edge = SubElement(root_node, 'mxCell', style="edgeStyle=orthogonalEdgeStyle;rounded=1;jettySize=auto;html=1;", edge="1", parent="1", source=ids[src], target=ids[dst])
    SubElement(edge, 'mxGeometry', relative="1", as_="geometry")


create_node("1", "Система турнірів", 300, 20, "#fff2cc")
create_node("2", "Ігри", 100, 120, "#dae8fc")
create_node("3", "Турніри", 300, 120, "#d5e8d4")
create_node("4", "Матчі", 500, 120, "#f8cecc")
create_node("5", "Гравці", 100, 250, "#e1d5e7")
create_node("6", "Команди", 300, 250, "#e1d5e7")
create_node("7", "Подання (Views)", 500, 250, "#fff2cc")


connect("Система турнірів", "Ігри")
connect("Ігри", "Турніри")
connect("Турніри", "Матчі")
connect("Система турнірів", "Гравці")
connect("Гравці", "Команди")
connect("Команди", "Подання (Views)")


xml_str = minidom.parseString(tostring(mxfile)).toprettyxml(indent="  ")


file_path = "/mnt/data/tournament_system_ukr.drawio"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(xml_str)

file_path
