# Proxmox infrastructure with OpenTofu

I provisioned an Ubuntu container, built three K3s server VMs from one cloud image and added a separate VM for recovery drills. All three cluster nodes share a single Proxmox host. The design lets me test guest failures while leaving physical host recovery unproven.

## What I verified

| Environment | Test | Evidence |
|---|---|---|
| [Development container](environments/dev/) | Refreshed the container, verified its runtime settings and obtained a no-change plan. | [July 17, 2026](docs/live-validation.md) |
| [K3s servers](environments/k3s/) | Recovered a partial clone, checked all three guests and ran a full plan with no pending changes. | [July 25, 2026](docs/k3s-live-validation.md) |
| [Isolated restore lab](environments/restore-lab/) | Restored an etcd snapshot on one disposable VM and verified API readiness and two namespaces. | [November 26, 2026](../../docs/etcd-restore-g2-evidence-2026-11-26.md) |

### How I handled a failed clone

The first API request failed authentication. Correcting the token identity exposed a second problem. Proxmox could clone the first VM but denied a configuration change. I checked the permissions shared by the token and its parent account, corrected the role and limited recovery to the affected VM. A final plan covered all three VMs. The [troubleshooting record](docs/k3s-live-validation.md#authentication-and-authorization-troubleshooting) explains each failure and the remaining access review.

### Development LXC

The July test used the settings below. The [example inputs](terraform.tfvars.example) illustrate a different container ID and memory allocation.

| Setting | Value |
|---|---|
| Container ID | 337 |
| Hostname | `ubuntu-dev-01` |
| CPU | 2 cores |
| Memory | 3072 MB |
| Disk | 16 GB |
| Network | DHCP on `vmbr0` |
| Container type | Unprivileged |
| Start on boot | Enabled |

See [LXC Live Validation](docs/live-validation.md).

### K3s VM Infrastructure

The July deployment explicitly selected `vmbr1`. The [variable default](environments/k3s/variables.tf) is `vmbr0`. Review the bridge in the plan before provisioning.

| Node | VM ID | Reserved address | Network |
|---|---:|---|---|
| `k3s-server-01` | 401 | `10.20.0.101` | Isolated `vmbr1` |
| `k3s-server-02` | 402 | `10.20.0.102` | Isolated `vmbr1` |
| `k3s-server-03` | 403 | `10.20.0.103` | Isolated `vmbr1` |

Each node is a full clone of a sanitized Ubuntu 24.04 cloud-image template with four CPU cores, 6144 MB of memory, a 32 GB disk, QEMU guest-agent support, cloud-init, automatic startup, and serial-console access.

OPNsense provides DHCP, DNS forwarding, outbound NAT, and the gateway for the isolated lab. OpenTofu does not manage the OPNsense configuration or the upstream household network.

See:

- [Isolated K3s Restore Lab](environments/restore-lab/README.md)
- [K3s Environment Guide](environments/k3s/README.md)
- [K3s Live Validation](docs/k3s-live-validation.md)

## Responsibility Boundaries

The project separates infrastructure lifecycle from operating-system configuration:

| Layer | Responsibility |
|---|---|
| OpenTofu | Proxmox containers, VMs, disks, CPU, memory, networking, cloning, and startup policy |
| Cloud-init | Initial hostname, automation user, SSH public key, and first-boot initialization |
| Ansible | Packages, Linux baseline, SSH policy, services, and K3s installation |
| OPNsense | Isolated lab routing, DHCP reservations, DNS forwarding, firewall policy, and NAT |
| K3s | Cluster control plane, embedded etcd, scheduling, and Kubernetes services |

This separation makes each layer independently testable and prevents configuration-management concerns from being embedded in the infrastructure module.

## Finding the code

Each directory under [environments](environments/) is a separate OpenTofu root. The [container module](modules/ubuntu-lxc/) manages the development LXC. The [VM module](modules/ubuntu-vm/) powers both the cluster and the disposable restore guest. The [archive](archive/) preserves the original prototype for historical comparison.

## Reusable Ubuntu VM Module

The `ubuntu-vm` module supports:

- Full cloning from a Proxmox template
- Stable VM IDs, names, tags, and MAC addresses
- Configurable CPU, memory, disk, storage, and bridge
- Cloud-init user and SSH public-key injection
- DHCP or environment-defined IP configuration
- QEMU guest-agent integration
- Start-on-boot behavior
- Validated startup order and delay values
- Serial socket and `VGA serial0` recovery access
- Outputs for VM ID, VM name and Proxmox node name

Input validation rejects invalid resource sizes, malformed MAC addresses, and negative or fractional startup values before the provider can modify infrastructure.

## Requirements

- Proxmox VE with API access
- OpenTofu 1.10.0 or newer
- A compatible Proxmox template
- The `bpg/proxmox` provider
- Proxmox storage and virtual bridges
- A dedicated API service identity
- Appropriate datastore, network, system, VM, and guest-agent permissions
- An SSH public key for the cloud-init automation user
- A gateway and DHCP service for isolated environments

The K3s environment was validated with:

- OpenTofu 1.12.4
- `bpg/proxmox` provider 0.66.0
- Proxmox VE 9.2.x
- Ubuntu 24.04 Noble

## Safe Workflow

Run these commands from the repository root. The [CI workflow](../../.github/workflows/infrastructure-validation.yml) validates source configuration. Checking drift requires separate authenticated access.

Initialize:

```bash
tofu -chdir=proxmox/opentofu/environments/k3s init
```

Check formatting and configuration:

```bash
tofu fmt -check proxmox/opentofu/modules/ubuntu-vm
tofu fmt -check proxmox/opentofu/environments/k3s
tofu -chdir=proxmox/opentofu/environments/k3s validate
```

Review the entire environment:

```bash
tofu -chdir=proxmox/opentofu/environments/k3s plan
```

Apply only after reviewing every proposed action and resolving the exact target resources:

```bash
tofu -chdir=proxmox/opentofu/environments/k3s apply
```

Targeted operations may be useful for controlled canary deployment or recovery, but a normal full plan is always required afterward.

## Security Practices

- Real `terraform.tfvars` files are excluded from Git
- OpenTofu state and saved plans are excluded from Git
- Provider caches and local override files are excluded from Git
- Example files contain placeholder credentials only
- API tokens are marked sensitive
- Read-only and provisioning workflows use separate tokens
- Provisioning uses a purpose-built Proxmox role
- Effective permissions are verified for privilege-separated tokens
- OPNsense configuration exports remain outside the repository
- Cloud-image templates are sanitized before reuse
- State files are treated as sensitive infrastructure data
- Previously exposed credentials were revoked and replaced

## Validation Approach

Infrastructure is not considered complete after a successful apply alone.

Validation includes:

1. OpenTofu formatting and configuration validation
2. Plan review before every apply
3. Guest-agent verification of MAC and IP mappings
4. Hostname and cloud-init verification
5. Default-route, NAT, and DNS checks
6. Service checks inside each guest
7. A final non-targeted OpenTofu plan
8. Confirmation that no drift or pending replacement remains

This workflow distinguishes successful resource creation from a validated, operational environment.

## Current Limitations

- OpenTofu state remains local rather than using a remote backend
- The examples and environment defaults set `proxmox_insecure = true`, which skips certificate verification. Use a trusted certificate and set the flag to `false` for a verified connection.
- OPNsense and DHCP reservations are external prerequisites
- The management workstation does not directly route into the isolated subnet
- Management access to the isolated subnet intentionally depends on a restricted, forwarding-only Proxmox bastion
- The broader parent API ACL requires staged hardening after both tokens are verified
- The isolated restore tested one server. Full host recovery and multi-node recovery remain open.
- The [storage demo](../../kubernetes/storage-demo/README.md) restored an application archive to a fresh volume on December 10, 2026. The source and backup share one storage system.
- [Argo CD](../../kubernetes/argocd/README.md) uses manual reconciliation for WebDemo. Automated self-healing and pruning remain disabled.
