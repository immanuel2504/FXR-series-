"""Add response examples and error responses to FXR90-rest-api.yaml."""
from __future__ import annotations

import re
from pathlib import Path

YAML_PATH = Path(r"c:\Users\Admin\Desktop\FXR-Series\FXR90-rest-api.yaml")

IOTC_ERROR_SCHEMA = """    IotcErrorResponse:
      type: object
      description: Standard IoT Connector error response returned for failed REST API calls.
      properties:
        code:
          type: number
          description: IoT Connector error code.
        message:
          type: string
          description: Human-readable error description.
      required:
      - code
      - message
"""

EMPTY_STRING_EXAMPLE = "              example: ''\n"

EXAMPLES: dict[tuple[str, str], str] = {
    ("get", "/cloud/localRestLogin"): (
        "              examples:\n"
        "                success:\n"
        "                  summary: Successful login\n"
        "                  value:\n"
        "                    code: 0\n"
        "                    message: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.example-bearer-token\n"
    ),
    ("get", "/cloud/app-led"): "              example:\n                status: DEFAULT\n",
    ("put", "/cloud/app-led"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/stack-led"): (
        "              example:\n"
        "                status: DEFAULT\n"
        "                color: green\n"
        "                brightness: low\n"
        "                flash: false\n"
        "                seconds: 0\n"
        "                seconds_remaining: 0\n"
    ),
    ("put", "/cloud/stack-led"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/gpo"): (
        "              example:\n"
        "                '1': LOW\n"
        "                '2': LOW\n"
        "                '3': HIGH\n"
        "                '4': LOW\n"
    ),
    ("put", "/cloud/gpo"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/gpi"): (
        "              example:\n"
        "                '1': LOW\n"
        "                '2': HIGH\n"
        "                '3': LOW\n"
        "                '4': LOW\n"
    ),
    ("put", "/cloud/region"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/mode"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/start"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/stop"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/config"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/pass-through"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/cloudConfig"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/cableLossCompensation"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/reboot"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/preSelection"): "              example:\n                preSelection: enabled\n",
    ("put", "/cloud/preSelection"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/updatePassword"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/logs"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/logs/syslog"): (
        "              example:\n"
        "                filename: syslog.tar.gz\n"
        "                binary: H4sIAAAAAAAAA+3BMQEAAADCoPVP7WsIoAAAAAAAAPBuCAAA\n"
    ),
    ("delete", "/cloud/logs/syslog"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/logs/RcLog"): (
        "              example:\n"
        "                filename: rcLog.tar.gz\n"
        "                binary: H4sIAAAAAAAAA+3BMQEAAADCoPVP7WsIoAAAAAAAAPBuCAAA\n"
    ),
    ("get", "/cloud/logs/RgWarningLog"): (
        "              example:\n"
        "                filename: rgWarningLog.tar.gz\n"
        "                binary: H4sIAAAAAAAAA+3BMQEAAADCoPVP7WsIoAAAAAAAAPBuCAAA\n"
    ),
    ("get", "/cloud/logs/RgErrorLog"): (
        "              example:\n"
        "                filename: rgErrorLog.tar.gz\n"
        "                binary: H4sIAAAAAAAAA+3BMQEAAADCoPVP7WsIoAAAAAAAAPBuCAAA\n"
    ),
    ("get", "/cloud/logs/radioPacketLog"): (
        "              example:\n"
        "                filename: radioPacketLog.tar.gz\n"
        "                binary: H4sIAAAAAAAAA+3BMQEAAADCoPVP7WsIoAAAAAAAAPBuCAAA\n"
    ),
    ("delete", "/cloud/logs/radioPacketLog"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/timeZone"): (
        "              example:\n"
        "                timeZone: (GMT-05:00) Eastern Time (US & Canada)\n"
    ),
    ("put", "/cloud/timeZone"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/ntpServer"): "              example:\n                server: pool.ntp.org\n",
    ("put", "/cloud/ntpServer"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/certificates"): (
        "              examples:\n"
        "                installed_server_cert:\n"
        "                  value:\n"
        "                  - name: server-cert\n"
        "                    type: server\n"
        "                    serial: '01AB23CD45EF6789'\n"
        "                    installTime: '2025-01-15T10:30:00Z'\n"
        "                    validityStart: '2025-01-01T00:00:00Z'\n"
        "                    validityEnd: '2027-01-01T00:00:00Z'\n"
        "                    issuerName: CN=Zebra CA\n"
        "                    subjectName: CN=FXR90-Reader\n"
        "                    publickey: |\n"
        "                      -----BEGIN PUBLIC KEY-----\n"
        "                      MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAexample\n"
        "                      -----END PUBLIC KEY-----\n"
    ),
    ("put", "/cloud/certificates"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/certificates/{certname}"): EMPTY_STRING_EXAMPLE,
    ("delete", "/cloud/certificates/{certname}"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/caCertificates/{caname}"): EMPTY_STRING_EXAMPLE,
    ("delete", "/cloud/caCertificates/{caname}"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/network"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/readerLocation"): (
        "              example:\n"
        "                latitude: '37.7749'\n"
        "                longitude: '-122.4194'\n"
        "                satellitesUsed: 8\n"
        "                lastReportedTime: '2026-05-21T13:46:16.955Z'\n"
    ),
    ("get", "/cloud/eSimConfig"): (
        "              example:\n"
        "                eid: '89033023456789012345678901234567'\n"
        "                imei: '356789012345678'\n"
        "                profiles:\n"
        "                - profileNickName: Primary\n"
        "                  provider: Verizon\n"
        "                  iccid: '89014103211118510720'\n"
        "                  enabled: true\n"
    ),
    ("put", "/cloud/eSimConfig"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/os"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/revertbackOS"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/apps/install"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/apps/{appname}/start"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/apps/{appname}/stop"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/apps/{appname}/autostart"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/setdataToRG"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/apps/{appname}/pass-through"): (
        "              example:\n"
        "                status: ok\n"
        "                message: Command accepted by user application\n"
    ),
    ("put", "/cloud/apps/{appname}/uninstall"): EMPTY_STRING_EXAMPLE,
    ("get", "/cloud/hostName"): "              example:\n                hostName: fxr90-233575230d0028\n",
    ("put", "/cloud/hostName"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/impinjGen2X"): EMPTY_STRING_EXAMPLE,
    ("put", "/cloud/ble-config"): EMPTY_STRING_EXAMPLE,
}

ERROR_EXAMPLES = """              examples:
                {name}:
                  summary: {summary}
                  value:
                    code: {code}
                    message: {message}
"""

ERROR_BLOCKS = {
    "401": (
        "        '401':\n"
        "          description: Unauthorized\n"
        "          content:\n"
        "            application/json:\n"
        "              schema:\n"
        "                $ref: '#/components/schemas/IotcErrorResponse'\n"
        + ERROR_EXAMPLES.format(
            name="unauthorized",
            summary="Missing or invalid authentication",
            code=2,
            message="Authentication failed",
        )
    ),
    "401_login": (
        "        '401':\n"
        "          description: Unauthorized\n"
        "          content:\n"
        "            application/json:\n"
        "              schema:\n"
        "                $ref: '#/components/schemas/IotcErrorResponse'\n"
        + ERROR_EXAMPLES.format(
            name="invalid_credentials",
            summary="Invalid admin credentials",
            code=2,
            message="Invalid username or password",
        )
    ),
    "404": (
        "        '404':\n"
        "          description: Not Found\n"
        "          content:\n"
        "            application/json:\n"
        "              schema:\n"
        "                $ref: '#/components/schemas/IotcErrorResponse'\n"
        + ERROR_EXAMPLES.format(
            name="invalid_uri",
            summary="Invalid endpoint path",
            code=7,
            message="Requested URI is not a valid REST endpoint",
        )
    ),
    "422": (
        "        '422':\n"
        "          description: Unprocessable Entity\n"
        "          content:\n"
        "            application/json:\n"
        "              schema:\n"
        "                $ref: '#/components/schemas/IotcErrorResponse'\n"
        + ERROR_EXAMPLES.format(
            name="invalid_payload",
            summary="Invalid request body",
            code=1,
            message="Invalid payload for this API",
        )
    ),
    "500": (
        "        '500':\n"
        "          description: Internal Server Error\n"
        "          content:\n"
        "            application/json:\n"
        "              schema:\n"
        "                $ref: '#/components/schemas/IotcErrorResponse'\n"
        + ERROR_EXAMPLES.format(
            name="internal_error",
            summary="Reader internal error",
            code=1,
            message="Internal server error while processing the request",
        )
    ),
}

EXISTING_ERROR_EXAMPLE_PATCHES = [
    (
        "                $ref: '#/components/schemas/SetCablelosscompensationResponse400'\n",
        "                $ref: '#/components/schemas/SetCablelosscompensationResponse400'\n"
        + ERROR_EXAMPLES.format(
            name="invalid_read_point",
            summary="Invalid cable loss values",
            code=1,
            message="Invalid cableLength or cableLossPerHundredFt for read point",
        ),
    ),
    (
        "                $ref: '#/components/schemas/SetCablelosscompensationResponse500'\n",
        "                $ref: '#/components/schemas/SetCablelosscompensationResponse500'\n"
        + ERROR_EXAMPLES.format(
            name="persist_failed",
            summary="Failed to save cable loss compensation",
            code=1,
            message="Failed to persist cable loss compensation configuration",
        ),
    ),
    (
        "                $ref: '#/components/schemas/GetImpinjGen2XResponse500'\n",
        "                $ref: '#/components/schemas/GetImpinjGen2XResponse500'\n"
        + ERROR_EXAMPLES.format(
            name="read_failed",
            summary="Failed to read Gen2X configuration",
            code=1,
            message="Failed to retrieve Impinj Gen2X configuration",
        ),
    ),
    (
        "                $ref: '#/components/schemas/SetImpinjGen2XResponse422'\n",
        "                $ref: '#/components/schemas/SetImpinjGen2XResponse422'\n"
        + ERROR_EXAMPLES.format(
            name="validation_error",
            summary="Invalid Gen2X configuration",
            code=1,
            message="Mutually exclusive Gen2X features cannot be configured together",
        ),
    ),
    (
        "                $ref: '#/components/schemas/SetImpinjGen2XResponse500'\n",
        "                $ref: '#/components/schemas/SetImpinjGen2XResponse500'\n"
        + ERROR_EXAMPLES.format(
            name="persist_failed",
            summary="Failed to save Gen2X configuration",
            code=1,
            message="Failed to persist Impinj Gen2X configuration",
        ),
    ),
]


def add_iotc_schema(text: str) -> str:
    if "IotcErrorResponse:" in text:
        return text
    return text.replace("  schemas:\n    inventorysettings.v1:", "  schemas:\n" + IOTC_ERROR_SCHEMA + "    inventorysettings.v1:")


def has_200_example(resp_block: str) -> bool:
    seg = _response_200_segment(resp_block)
    if seg is None:
        return True
    return "examples:" in seg or "example:" in seg


def _response_200_segment(op_block: str) -> str | None:
    if "'200':" not in op_block:
        return None
    seg = op_block.split("'200':", 1)[1]
    for marker in [
        "\n        '400':",
        "\n        '401':",
        "\n        '403':",
        "\n        '404':",
        "\n        '422':",
        "\n        '500':",
        "\n      security:",
    ]:
        if marker in seg:
            seg = seg.split(marker, 1)[0]
            break
    return seg


def inject_200_example(op_block: str, example_text: str) -> str:
    if has_200_example(op_block):
        return op_block

    seg = _response_200_segment(op_block)
    if seg is None:
        return op_block

    ref_match = re.search(r"\$ref: '#/components/schemas/[^']+'\n", seg)
    if ref_match:
        insert_at = op_block.index("'200':") + len("'200':") + ref_match.end()
        return op_block[:insert_at] + example_text + op_block[insert_at:]

    bare_match = re.search(r"description: (?:OK|Success)\n", seg)
    if bare_match and "content:" not in seg:
        insert_at = op_block.index("'200':") + len("'200':") + bare_match.end()
        content = (
            "          content:\n"
            "            application/json:\n"
            "              schema:\n"
            "                type: string\n"
            "                description: Returns an empty string on success.\n"
            + example_text
        )
        return op_block[:insert_at] + content + op_block[insert_at:]

    return op_block


def inject_errors(op_block: str, method: str, path: str) -> str:
    has_body = "requestBody:" in op_block
    is_login = path == "/cloud/localRestLogin"

    to_add = []
    if "\n        '401':" not in op_block:
        to_add.append(ERROR_BLOCKS["401_login" if is_login else "401"])
    if "\n        '404':" not in op_block:
        to_add.append(ERROR_BLOCKS["404"])
    if has_body and "\n        '422':" not in op_block:
        to_add.append(ERROR_BLOCKS["422"])
    if "\n        '500':" not in op_block:
        to_add.append(ERROR_BLOCKS["500"])

    if not to_add:
        return op_block

    insertion = "".join(to_add)
    anchor = "\n      security:\n      - bearerAuth:"
    if anchor in op_block:
        return op_block.replace(anchor, "\n" + insertion.rstrip("\n") + anchor, 1)

    anchor = "\n      security:\n      - basicAuth:"
    if anchor in op_block:
        return op_block.replace(anchor, "\n" + insertion.rstrip("\n") + anchor, 1)

    return op_block


def process_paths(text: str) -> str:
    parts = re.split(r"(?=^  /cloud/)", text, flags=re.M)
    out = [parts[0]]
    for part in parts[1:]:
        path_match = re.match(r"^  (/cloud/[^\n:]+)", part)
        if not path_match:
            out.append(part)
            continue
        path = path_match.group(1)
        methods = list(re.finditer(r"^    (get|put|post|delete):\n", part, re.M))
        if not methods:
            out.append(part)
            continue

        chunks = []
        pos = 0
        for idx, m in enumerate(methods):
            method = m.group(1)
            start = m.start()
            end = methods[idx + 1].start() if idx + 1 < len(methods) else len(part)
            block = part[start:end]
            key = (method, path)
            if key in EXAMPLES:
                block = inject_200_example(block, EXAMPLES[key])
            block = inject_errors(block, method, path)
            chunks.append(part[pos:start])
            chunks.append(block)
            pos = end
        chunks.append(part[pos:])
        out.append("".join(chunks))
    return "".join(out)


def patch_existing_error_examples(text: str) -> str:
    for old, new in EXISTING_ERROR_EXAMPLE_PATCHES:
        if old in text and "examples:" not in text[text.find(old) : text.find(old) + 120]:
            text = text.replace(old, new, 1)
    return text


def main() -> None:
    text = YAML_PATH.read_text(encoding="utf-8")
    text = add_iotc_schema(text)
    text = process_paths(text)
    text = patch_existing_error_examples(text)
    YAML_PATH.write_text(text, encoding="utf-8", newline="\n")
    print("Updated", YAML_PATH)


if __name__ == "__main__":
    main()
