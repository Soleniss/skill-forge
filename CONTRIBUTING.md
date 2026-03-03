# Contributing to Skill Forge

Thank you for your interest in contributing to Skill Forge!

## Code of Conduct

- Be respectful and constructive
- Focus on what is best for the community
- Show empathy towards other community members

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

Bug reports should include:
- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages (if any)

### Suggesting Enhancements

Enhancement suggestions are welcomed! Please:
- Use a clear and descriptive title
- Provide a detailed description of the suggested enhancement
- Explain why this enhancement would be useful

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/skill-forge.git

# Navigate to directory
cd skill-forge

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run tests
python skill_forge/final_verification.py
```

## Coding Standards

- Follow PEP 8 style guidelines
- Add docstrings to all functions and classes
- Write tests for new functionality
- Keep functions focused and simple
- Add type hints where appropriate

## Security Considerations

When contributing, keep in mind:
- All user input must be validated
- Paths must be sanitized
- No hardcoded sensitive information
- Error messages should not leak sensitive data
- Consider security implications of all changes

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Contact

For questions or discussions, please open an issue on GitHub.
