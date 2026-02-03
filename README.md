# Real Estate Management Module

## Description

A comprehensive real estate management module for Odoo 19.0 that helps you manage properties, owners, and sales.

## Features

- **Property Management**: Track properties with detailed information including bedrooms, living area, garden, garage, etc.
- **Owner Management**: Manage property owners with contact information
- **Property Tags**: Categorize properties using customizable tags
- **Status Tracking**: Track property status (Draft, Pending, Sold, Closed)
- **Property History**: Automatic logging of status changes
- **Sale Order Integration**: Link properties to sale orders
- **Access Rights**: User and Manager groups with different permission levels
- **Automated Sequence**: Auto-generated property references
- **Late Property Detection**: Automated cron job to check overdue properties

## Models

- `property`: Main property model with all property details
- `property.line`: Property line items
- `property.history`: Property status change history
- `owner`: Property owners
- `tag`: Property tags
- `sale.order`: Extended to include property field

## Installation

1. Copy the module to your Odoo addons directory
2. Update the app list
3. Install the "Real Estate" module

## Dependencies

- base
- mail
- sale
