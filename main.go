package main

func main() {
	installTerragrunt()
	installTerramate()

	// List the content of the current directory
	listDirectoryContent("/github/workspace")

	// Get changed stacks using Terramate
	terramateGetChangedStacks()
}
