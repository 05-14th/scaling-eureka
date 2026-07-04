# Scaling Eureka

A Python tool for importing and managing business data into Monday.com.

## Overview

This project automates the process of creating and managing business items in Monday.com boards. It provides a command-line interface for inputting business information and automatically populating Monday.com with structured data.

## Features

- **Automated Data Creation**: Create Monday.com items with business details (name, address, tenant information)
- **GraphQL Integration**: Uses Monday.com's GraphQL API for reliable data mutations
- **Status Management**: Automatically assigns status labels to created items
- **Date Tracking**: Includes automatic creation date stamping
- **Person Assignment**: Assigns team members to created items

## Prerequisites

- Python 3.x
- `requests` library
- Monday.com API token

## Installation

1. Clone the repository:
```bash
git clone https://github.com/05-14th/scaling-eureka.git
cd scaling-eureka
```

2. Install dependencies:
```bash
pip install requests
```

3. Set up your Monday.com API token as an environment variable:
```bash
export MONDAY_API_TOKEN="your_api_token_here"
```

## Configuration

Before running the script, configure the following in `monday_importer.py`:

- `BOARD_ID`: Your Monday.com board ID (currently: `9519463278`)
- `GROUP_ID`: The group where items will be created (currently: `"topics"`)
- Column IDs for your custom fields (adjust if your board structure differs)

## Usage

Run the script:
```bash
python monday_importer.py
```

You'll be prompted to enter:
- **Item ID**: The identifier for the item
- **Business Name**: The name of the business
- **Address**: The business address
- **Tenant Name**: The tenant associated with the business

The script will create a new item in your Monday.com board with all the provided information.

## Data Mapping

The script maps user input to Monday.com columns:

| Input | Column | Type |
|-------|--------|------|
| Business Name | `text_mkshzsyk` & `text_mksh30hc` | Text |
| Address | `text_mkshbqaz` | Text |
| Tenant Name | `text_mkshzh63` | Text |
| Created Date | `date_mkshtx1` | Date |
| Status | `status` | Status (Buy Tenant) |
| Team Members | `person` | People |

## Environment Variables

- `MONDAY_API_TOKEN` (required): Your Monday.com API authentication token

**Security Note**: Never hardcode API tokens in the source code. Always use environment variables for sensitive credentials.

## Planned Features

- [ ] GUI using PyUI Builder
- [ ] Update functionality for existing items
- [ ] Environment configuration file for safe version control
- [ ] User account features and authentication
- [ ] AI-powered data generation with location gathering

## API Documentation

This tool uses the Monday.com GraphQL API. For more information, visit:
- [Monday.com API Documentation](https://monday.com/api-documentation)
- [GraphQL Mutations](https://monday.com/api-documentation/docs)

## Error Handling

If the API request fails, the script will raise a `RuntimeError` with the error details from Monday.com.

## License

This project is for personal/internal use.

## Support

For issues or questions, please check the GitHub repository.
