# -*- mode: ruby -*-
# vi: set ft=ruby :
Vagrant.configure("2") do |config|
  config.vm.define "lab-node1" do |cfg|
    cfg.vm.box = "almalinux/8"
    cfg.vm.box_version = "8.10.20250220"
    cfg.vm.provider "virtualbox" do |vb|
      vb.name = "lab-node1"
      vb.cpus = 2
      vb.memory = 2048
    end
    cfg.vm.host_name = "lab-node1"
    cfg.vm.network "private_network", ip: "192.168.1.10"
    cfg.vm.network "forwarded_port", guest: 22, host: 60010, auto_correct: true, id: "ssh"
    cfg.vm.synced_folder "../data", "/vagrant", disabled: true
    cfg.vm.provision "shell", path: "install_pkg.sh"
    cfg.vm.provision "file", source: "ping_2_nds.sh", destination: "ping_2_nds.sh"
  end

  (2..4).each do |i|
    config.vm.define "lab-node#{i}" do |cfg|
      cfg.vm.box = "almalinux/8"
      cfg.vm.provider "virtualbox" do |vb|
        vb.name = "lab-node#{i}"
        vb.cpus = 2
        vb.memory = 2048
        vb.customize ["modifyvm", :id, "--groups", "/lab-nodes"]
      end
      cfg.vm.host_name = "lab-node#{i}"
      cfg.vm.network "private_network", ip: "192.168.1.1#{i}"
      cfg.vm.network "forwarded_port", guest: 22, host: "6010#{i}", auto_correct: true, id: "ssh"
      cfg.vm.synced_folder "../data", "/vagrant", disabled: true
    end
  end
end
