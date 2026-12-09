package main

import (
	"log"
	"os"
	"os/exec"
)

func getEnv(key, fallback string) string {
	if value, ok := os.LookupEnv(key); ok {
		return value
	}
	return fallback
}

func listDirectoryContent(directory string) {
	cmd := exec.Command("ls", "-la", directory)
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	if err := cmd.Run(); err != nil {
		log.Fatal(err)
	}
}
