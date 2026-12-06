from itertools import islice

# genops inspects opcodes only; it does not deserialize or execute pickle data.
from pickletools import genops  # nosec B403
from typing import Any, cast

from javaobj import JavaByteArray, JavaClass, JavaObject, dumps
from javaobj.constants import ClassDescFlags


def _class_descriptor(
    name: str,
    serial_version_uid: int,
    fields: tuple[tuple[str, str], ...] = (),
    superclass: JavaClass | None = None,
    *,
    write_method: bool = False,
) -> JavaClass:
    descriptor = JavaClass()
    descriptor.name = name
    descriptor.serialVersionUID = serial_version_uid
    descriptor.flags = ClassDescFlags.SC_SERIALIZABLE
    if write_method:
        descriptor.flags |= ClassDescFlags.SC_WRITE_METHOD
    descriptor.fields_names = [field for field, _ in fields]
    descriptor.fields_types = [kind for _, kind in fields]
    descriptor.superclass = superclass
    return descriptor


# These serialVersionUIDs are part of Java's standard serialization format.
_NUMBER_CLASS = _class_descriptor("java.lang.Number", -8742448824652078965)
_LONG_CLASS = _class_descriptor(
    "java.lang.Long", 4290774380558885855, (("value", "J"),), _NUMBER_CLASS
)
_DOUBLE_CLASS = _class_descriptor(
    "java.lang.Double", -9172774392245257468, (("value", "D"),), _NUMBER_CLASS
)
_BOOLEAN_CLASS = _class_descriptor(
    "java.lang.Boolean", -3665804199014368530, (("value", "Z"),)
)
_BYTE_ARRAY_CLASS = _class_descriptor("[B", -5984413125824719648)
_BIG_INTEGER_CLASS = _class_descriptor(
    "java.math.BigInteger",
    -8287574255936472291,
    (
        ("bitCount", "I"),
        ("bitLength", "I"),
        ("firstNonzeroByteNum", "I"),
        ("lowestSetBit", "I"),
        ("signum", "I"),
        ("magnitude", "[B"),
    ),
    _NUMBER_CLASS,
    write_method=True,
)


class _JavaBoxedNumber(JavaObject):
    value: int | float


class _JavaBigInteger(JavaObject):
    bitCount: int
    bitLength: int
    firstNonzeroByteNum: int
    lowestSetBit: int
    signum: int
    magnitude: JavaByteArray


def _big_integer(value: int) -> JavaObject:
    result = _JavaBigInteger()
    result.classdesc = _BIG_INTEGER_CLASS
    # BigInteger.writeObject uses these markers for legacy, uncomputed caches.
    result.bitCount = -1
    result.bitLength = -1
    result.firstNonzeroByteNum = -2
    result.lowestSetBit = -2
    result.signum = (value > 0) - (value < 0)
    magnitude = abs(value)
    data = magnitude.to_bytes((magnitude.bit_length() + 7) // 8, "big")
    result.magnitude = JavaByteArray(data, _BYTE_ARRAY_CLASS)
    return result


def serialize_number(value: int | float) -> bytes:
    result = _JavaBoxedNumber()
    if isinstance(value, bool):
        result.classdesc = _BOOLEAN_CLASS
    elif isinstance(value, int) and -(1 << 63) <= value < (1 << 63):
        result.classdesc = _LONG_CLASS
    elif isinstance(value, int):
        return dumps(_big_integer(value))
    else:
        result.classdesc = _DOUBLE_CLASS
    result.value = value
    return dumps(result)


def java_number_value(obj: Any) -> Any:
    if obj.classdesc.name != "java.math.BigInteger":
        return obj.value
    magnitude = int.from_bytes(bytes(part & 0xFF for part in obj.magnitude), "big")
    if obj.signum not in (-1, 0, 1) or (obj.signum == 0) != (magnitude == 0):
        raise ValueError("Invalid Java BigInteger")
    return obj.signum * magnitude


def _legacy_scalar(data: bytes) -> tuple[str, Any]:
    operations = list(islice(genops(data), 5))
    names = [operation.name for operation, _, _ in operations]
    if (
        len(operations) not in (3, 4)
        or names[0] != "PROTO"
        or names[-1] != "STOP"
        or operations[-1][2] != len(data) - 1
    ):
        raise ValueError("Unsupported legacy numeric encoding")
    if len(operations) == 4:
        _, frame_size, frame_position = operations[1]
        # genops receives bytes, so each opcode position is an integer.
        position = cast(int, frame_position)
        if names[1] != "FRAME" or frame_size != len(data) - position - 9:
            raise ValueError("Invalid legacy numeric frame")
    operation, value, _ = operations[-2]
    return operation.name, value


def legacy_number_value(data: bytes) -> int | float | bool:
    # Inspect the old numeric pickle format without executing pickle operations.
    name, value = _legacy_scalar(data)
    if name in {"BININT", "BININT1", "BININT2", "LONG1", "LONG4", "BINFLOAT"}:
        # pickletools already decodes the allowed numeric opcodes into numbers.
        return cast(int | float, value)
    if name == "NEWTRUE":
        return True
    if name == "NEWFALSE":
        return False
    raise ValueError("Unsupported legacy numeric encoding")
