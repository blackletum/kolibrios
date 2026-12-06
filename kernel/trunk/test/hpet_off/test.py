#!/usr/bin/python3
import sys

sys.path.append('../')
import common


def run(root_dir, test_dir):
    # Without the HPET the kernel measures the CPU frequency through the PIT.
    qemu = common.run(root_dir, test_dir, "-no-hpet")
    qemu.wait_for_debug_log("K : OS version: ", timeout = 10)
    qemu.wait_for_debug_log(
        "K : driver /sys/drivers/PS2MOUSE.SYS mapped to ", timeout = 30)
    qemu.kill()
