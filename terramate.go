package main

import (
	"log"
	"os"
	"os/exec"
)

func terramateGetChangedStacks() {
	cmd := exec.Command("terramate", "list", "--changed", "--chdir", "/github/workspace")
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	if err := cmd.Run(); err != nil {
		log.Fatal(err)
	}
}
