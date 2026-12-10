# Cloud · Security · DevOps Hands-On Labs

`정보보안 기반 클라우드, 서버 DevOps 인프라 및 네트워크 구성을 통한 실무형 엔지니어 양성` 과정(4세대아카데미컴퓨터학원 · 752시간 · 2025.03 ~ 2025.08)에서 직접 실습한 IaC, CI/CD, 네트워크 자동화(NetDevOps), 서버 구성관리 코드를 정리한 저장소입니다.

*(※ 공개 저장소 보안을 위해 계정명·SSH 키·비밀번호는 환경변수 및 예시 플레이스홀더로 치환했습니다.)*

## 구성 목록

### 1. Terraform — AWS VPC 및 kubeadm Kubernetes 클러스터 자동 프로비저닝
- `terraform-aws-k8s-main.tf`: AWS VPC, Public/Private Subnet, IGW, NAT Gateway, Route Table, Security Group, EC2 Master/Worker 3노드 및 `user_data`(containerd + kubeadm + Weave CNI) 자동 구성
- `terraform-aws-k8s-variables.tf` / `terraform-aws-k8s-outputs.tf` / `terraform-aws-k8s.tfvars.example`

### 2. Docker · Jenkins · Ansible · AWS EKS CI/CD 무중단 배포
- `cicd-tomcat.Dockerfile`: Tomcat 기반 `.war` 배포 이미지
- `cicd-ansible-docker-build.yaml`: Docker 이미지 빌드·태깅·레지스트리 푸시 자동화 Playbook
- `cicd-eks-deployment.yaml`: `RollingUpdate`(`maxSurge: 1`, `maxUnavailable: 1`) Deployment 매니페스트
- `cicd-eks-service.yaml`: AWS LoadBalancer Service 매니페스트
- `cicd-ansible-eks-deploy.yaml`: Ansible 기반 `kubectl apply` 및 `rollout restart` 배포 Playbook

### 3. Python 네트워크 자동화 (NetDevOps — GNS3 Cisco IOS)
- `netdevops-netmiko-audit.py`: 다중 Cisco IOS 장비(`R1`, `SW1~SW3`) SSH 접속 후 인터페이스·라우팅·ARP 상태 일괄 점검
- `netdevops-napalm-config-diff.py`: `NAPALM` 기반 설정 병합(`load_merge_candidate`) → Diff 비교(`compare_config`) → 변경 시에만 반영(`commit_config`) / 미변경 시 롤백(`discard_config`)
- `netdevops-acl-loopback.cfg` / `netdevops-ospf.cfg`: ACL·Loopback 및 OSPF 설정 템플릿

### 4. Vagrant · Ansible 멀티노드 Linux 서버 자동화
- `infra-almalinux-multinode.Vagrantfile`: VirtualBox 기반 AlmaLinux 8 다중 노드(4대) 프로비저닝
- `infra-ansible-nginx-teardown.yaml`: Ansible `firewalld`·`service`·`dnf` 모듈을 활용한 Nginx/방화벽 멱등적 정리 Playbook
