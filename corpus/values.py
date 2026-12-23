import spytial
import json
from os import path, replace
from dataclasses import dataclass

from spytial.provider_system import CnDDataInstanceBuilder
from spytial.annotations import serialize_to_yaml_string

DIRECTORY = "python_values"

def compile(obj, filename : str):
    """
    Given an object to be diagrammed, save the corresponding JSON and YAML 
    files, which would be inputted to sPyTial's core, into separate files. Save 
    also the HTML renderer.
    """

    builder = CnDDataInstanceBuilder()
    instance = builder.build_instance(obj)
    spec = serialize_to_yaml_string(builder.get_collected_decorators())

    with open(path.join(DIRECTORY, f"{filename}.json"), "w") as file:
        json.dump(instance, file, indent=2)

    with open(path.join(DIRECTORY, f"{filename}.yaml"), "w") as file:
        file.write(spec)

    spytial.diagram(obj, method="file")
    replace(
        "spytial_visualization.html",
        path.join(DIRECTORY, f"{filename}.html")
    )


# primitive type
int_primitive = 1
compile(int_primitive, "int_primitive")

float_primitive = 1.0
compile(float_primitive, "float_primitive")

bool_primitive = True
compile(bool_primitive, "bool_primitive")

string_primitive = "Cynthia Chinasaokwu Onyedinmanasu Owezuke " + \
    "Amarachukwu Echimino Erivo"
compile(string_primitive, "string_primitive")

char_primitive = 'A'
compile(char_primitive, "char_primitive")

unit_primitive = "unit"
compile(unit_primitive, "unit_primitive")


# simple variant type
@spytial.attribute(field="tag")
@spytial.flag(name="hideDisconnectedBuiltIns")
@spytial.hideAtom(selector="NoneType")
class Vehicle:
    def __init__(self):
        self.tag = None
        self.cc = None
        self.reliant_robin = None
        self.wheels = None

    def __hash__(self):
        return hash((
            self.tag,
            self.cc,
            self.reliant_robin,
            self.wheels
        ))

    def __eq__(self, other):
        return hash(self) == hash(other)

    @classmethod
    def bike(cls):
        vehicle = Vehicle()
        vehicle.tag = "bike"
        return vehicle

    @classmethod
    def motorbike(cls, cc: int):
        vehicle = Vehicle()
        vehicle.tag = "motorbike"
        vehicle.cc = cc
        return vehicle

    @classmethod
    def car(cls, reliant_robin: bool):
        vehicle = Vehicle()
        vehicle.tag = "car"
        vehicle.reliant_robin = reliant_robin
        return vehicle

    @classmethod
    def lorry(cls, wheels: int):
        vehicle = Vehicle()
        vehicle.tag = "lorry"
        vehicle.wheels = wheels
        return vehicle

bike_vehicle = Vehicle.bike()
compile(bike_vehicle, "bike_vehicle")

motorbike_vehicle = Vehicle.motorbike(300)
compile(motorbike_vehicle, "motorbike_vehicle")

car_vehicle = Vehicle.car(False)
compile(car_vehicle, "car_vehicle")


@spytial.flag(name="hideDisconnectedBuiltIns")
class Shape:
    def __init__(self):
        pass

class Dot(Shape):
    def __init__(self):
        super().__init__()

class Circle(Shape):
    def __init__(self, radius: float):
        super().__init__()
        self.radius = radius

class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        super().__init__()
        self.width = width
        self.height = height

class Cuboid(Shape):
    def __init__(self, width: float, height: float, depth: float):
        super().__init__()
        self.width = width
        self.height = height
        self.depth = depth

dot_shape = Dot()
compile(dot_shape, "dot_shape")

circle_shape = Circle(2.0)
compile(circle_shape, "circle_shape")

rectangle_shape = Rectangle(2.0, 1.0)
compile(rectangle_shape, "rectangle_shape")

cuboid_shape = Cuboid(1.0, 2.0, 3.0)
compile(cuboid_shape, "cuboid_shape")


# list of simple variant type
short_list = [bike_vehicle, motorbike_vehicle, car_vehicle]
compile(short_list, "short_list")

long_list = []
for i in range(50):
    match i % 3:
        case 0:

            long_list.append(Dot())
        case 1:
            long_list.append(Circle(2.0))
        case 2:
            long_list.append(Rectangle(2.0, 1.0))
compile(long_list, "long_list")


# non-polymorphic recursive type
@spytial.attribute(field="value")
@spytial.flag(name="hideDisconnectedBuiltIns")
class IntTree:
    pass

class IntTreeLeaf(IntTree):
    pass

class IntTreeNode(IntTree):
    def __init__(self, left: IntTree, value: int, right: IntTree):
        self.left = left
        self.value = value
        self.right = right

int_tree = IntTreeNode(
    IntTreeLeaf(),
    1,
    IntTreeNode(
        IntTreeNode(
            IntTreeLeaf(),
            3,
            IntTreeLeaf()
        ),
        2,
        IntTreeLeaf()
    )
)
compile(int_tree, "int_tree")


# polymorphic recursive type
class Tree[T]:
    pass

class TreeLeaf[T](Tree[T]):
    pass

class TreeNode[T](Tree[T]):
    def __init__(self, left: Tree[T], value: T, right: Tree[T]):
        self.left = left
        self.value = value
        self.right = right

int_poly_tree = TreeNode[int](
    TreeLeaf[int](),
    1,
    TreeNode[int](
        TreeNode[int](
            TreeLeaf[int](),
            3,
            TreeLeaf[int]()
        ),
        2,
        TreeLeaf[int]()
    )
)
compile(int_poly_tree, "int_poly_tree")

vehicle_poly_tree = TreeNode[Vehicle](
    TreeLeaf[Vehicle](),
    bike_vehicle,
    TreeNode[Vehicle](
        TreeNode[Vehicle](
            TreeLeaf[Vehicle](),
            car_vehicle,
            TreeLeaf[Vehicle]()
        ),
        motorbike_vehicle,
        TreeLeaf[Vehicle]()
    )
)
compile(vehicle_poly_tree, "vehicle_poly_tree")


# functors
int_set = set([1, -3, 17, 5])
compile(int_set, "int_set")

vehicle_set = set([
    Vehicle.bike(),
    Vehicle.lorry(18),
    Vehicle.lorry(20),
    Vehicle.car(False),
    Vehicle.motorbike(300),
    Vehicle.motorbike(500),
    Vehicle.motorbike(1000)    
])
compile(vehicle_set, "vehicle_set")

int_vehicle_map = dict()
int_vehicle_map[0] = Vehicle.bike()
int_vehicle_map[10] = Vehicle.lorry(18)
int_vehicle_map[11] = Vehicle.lorry(20)
int_vehicle_map[20] = Vehicle.car(False)
int_vehicle_map[31] = Vehicle.motorbike(300)
int_vehicle_map[32] = Vehicle.motorbike(500)
int_vehicle_map[33] = Vehicle.motorbike(1000)
compile(int_vehicle_map, "int_vehicle_map")

vehicle_string_map = dict()
vehicle_string_map[Vehicle.bike()] = "bike"
vehicle_string_map[Vehicle.lorry(18)] = "small lorry"
vehicle_string_map[Vehicle.lorry(20)] = "big lorry"
vehicle_string_map[Vehicle.car(False)] = "car"
vehicle_string_map[Vehicle.motorbike(300)] = "small motorbike"
vehicle_string_map[Vehicle.motorbike(500)] = "medium motorbike"
vehicle_string_map[Vehicle.motorbike(1000)] = "big motorbike"
compile(vehicle_string_map, "vehicle_string_map")


# GADTs
class Expr[T]:
    pass

class ExprInt(Expr[int]):
    def __init__(self, value: int):
        self.value = value

class ExprBool(Expr[bool]):
    def __init__(self, value: bool):
        self.value = value

class ExprEq(Expr[bool]):
    def __init__(self, left: Expr[int], right: Expr[int]):
        self.left = left
        self.right = right

class ExprPlus(Expr[int]):
    def __init__(self, left: Expr[int], right: Expr[int]):
        self.left = left
        self.right = right

class ExprIf[T](Expr[T]):
    def __init__(self, scrutinee: Expr[bool], left: Expr[T], right: Expr[T]):
        self.scrutinee = scrutinee
        self.left = left
        self.right = right

expr = ExprIf[bool](
    ExprEq(
        ExprPlus(
            ExprInt(-1),
            ExprInt(2)
        ),
        ExprInt(1)
    ),
    ExprBool(False),
    ExprBool(True)
)
compile(expr, "expr")