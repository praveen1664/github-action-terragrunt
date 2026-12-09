package main

import (
	"log"
	"os"
	"os/exec"
)

func installTerragrunt() {
	terragruntVersion := getEnv("TERRAGRUNT_VERSION", "0.83.0")
	println(terragruntVersion)
	cmd := exec.Command("tenv", "tg", "install", terragruntVersion)
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	if err := cmd.Run(); err != nil {
		log.Fatal(err)
	}
}

func installTerramate() {
	terramateVersion := getEnv("TERRAMATE_VERSION", "0.14.2")
	println(terramateVersion)
	cmd := exec.Command("tenv", "tm", "install", terramateVersion)
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	if err := cmd.Run(); err != nil {
		log.Fatal(err)
	}
}
