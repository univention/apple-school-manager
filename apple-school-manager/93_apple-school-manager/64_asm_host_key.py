#!/usr/share/ucs-test/runner pytest-3 -s -l -v
## desc: test the host key of the Apple School Manager SFTP server
## tags: [apptest]  # noqa: ERA001
## exposure: safe  # noqa: ERA001
## packages:
##   - univention-apple-school-manager-connector

# SPDX-FileCopyrightText: 2026 Univention GmbH
# SPDX-License-Identifier: AGPL-3.0-only

import pytest
from paramiko.client import SSHClient
from paramiko.ssh_exception import SSHException
from univention.asm.asm_upload import ASM_PUBLIC_KEY

ASM_HOSTNAME = "upload.appleschoolcontent.com"


def test_server_offers_shipped_host_key() -> None:
    client = SSHClient()
    client.load_host_keys(ASM_PUBLIC_KEY)
    with client, pytest.raises(SSHException, match="No authentication methods available"):
        client.connect(
            ASM_HOSTNAME,
            username="asm-host-key-check",
            allow_agent=False,
            look_for_keys=False,
            timeout=30,
        )
