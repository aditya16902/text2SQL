"""
Configuration loaded from environment variables
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database Configuration
RDS_CONFIG = {
    'host': os.getenv('RDS_HOST'),
    'port': int(os.getenv('RDS_PORT', 5432)),
    'user': os.getenv('RDS_USER'),
    'password': os.getenv('RDS_PASSWORD'),
}

# Team Database Mapping
TEAM_DATABASES = {
    'sales': 'sales_db',
    'marketing': 'marketing_db',
    'operations': 'operations_db',
}

# User Credentials (from .env)
USERS = {
    'sales': {
        'username': os.getenv('SALES_USERNAME', 'sales'),
        'password': os.getenv('SALES_PASSWORD', 'sales123'),
        'database': 'sales_db',
        'team': 'sales'
    },
    'marketing': {
        'username': os.getenv('MARKETING_USERNAME', 'marketing'),
        'password': os.getenv('MARKETING_PASSWORD', 'marketing123'),
        'database': 'marketing_db',
        'team': 'marketing'
    },
    'operations': {
        'username': os.getenv('OPERATIONS_USERNAME', 'operations'),
        'password': os.getenv('OPERATIONS_PASSWORD', 'operations123'),
        'database': 'operations_db',
        'team': 'operations'
    }
}

# LLM API Configuration
PERPLEXITY_API_KEY = os.getenv('PERPLEXITY_API_KEY', '')
PERPLEXITY_MODEL = os.getenv('PERPLEXITY_MODEL', 'llama-3.1-sonar-small-128k-online')
PERPLEXITY_API_URL = os.getenv('PERPLEXITY_API_URL', 'https://api.perplexity.ai/chat/completions')

ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', '')
CLAUDE_MODEL = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-20250514')

# Application Settings
SECRET_KEY = os.getenv('SECRET_KEY', 'change-this-secret-key')
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 8080))

# CORS Settings
ALLOWED_ORIGINS_STR = os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000,http://127.0.0.1:3000')
ALLOWED_ORIGINS = [origin.strip() for origin in ALLOWED_ORIGINS_STR.split(',')]

# Table Metadata for SQL Generation
TABLE_METADATA = {
    'sales_db': {
        'customers': {
            'description': 'Customer information and contact details',
            'columns': {
                'customer_id': 'Unique customer identifier',
                'first_name': 'Customer first name',
                'last_name': 'Customer last name',
                'email': 'Customer email address',
                'phone': 'Contact phone number',
                'address': 'Street address',
                'city': 'City name',
                'state': 'State code',
                'zip_code': 'ZIP/postal code',
                'created_at': 'Account creation date'
            }
        },
        'products': {
            'description': 'Product catalog with pricing',
            'columns': {
                'product_id': 'Unique product identifier',
                'product_name': 'Product name',
                'category': 'Product category',
                'price': 'Product price',
                'stock_quantity': 'Available stock',
                'description': 'Product description'
            }
        },
        'orders': {
            'description': 'Customer orders',
            'columns': {
                'order_id': 'Unique order identifier',
                'customer_id': 'Reference to customer',
                'order_date': 'Order date and time',
                'total_amount': 'Total order amount',
                'status': 'Order status',
                'shipping_address': 'Delivery address'
            }
        },
        'order_items': {
            'description': 'Items in each order',
            'columns': {
                'order_item_id': 'Unique item identifier',
                'order_id': 'Reference to order',
                'product_id': 'Reference to product',
                'quantity': 'Quantity ordered',
                'unit_price': 'Price per unit',
                'subtotal': 'Line item total'
            }
        },
        'payments': {
            'description': 'Payment transactions',
            'columns': {
                'payment_id': 'Unique payment identifier',
                'order_id': 'Reference to order',
                'payment_date': 'Payment date',
                'payment_method': 'Payment method used',
                'amount': 'Payment amount',
                'status': 'Payment status'
            }
        }
    },
    'marketing_db': {
        'campaigns': {
            'description': 'Marketing campaigns',
            'columns': {
                'campaign_id': 'Unique campaign identifier',
                'campaign_name': 'Campaign name',
                'campaign_type': 'Type of campaign',
                'start_date': 'Start date',
                'end_date': 'End date',
                'budget': 'Campaign budget',
                'status': 'Campaign status'
            }
        },
        'leads': {
            'description': 'Sales leads from marketing',
            'columns': {
                'lead_id': 'Unique lead identifier',
                'first_name': 'Lead first name',
                'last_name': 'Lead last name',
                'email': 'Lead email',
                'phone': 'Lead phone',
                'source': 'Lead source',
                'status': 'Lead status'
            }
        },
        'email_metrics': {
            'description': 'Email campaign metrics',
            'columns': {
                'metric_id': 'Unique metric identifier',
                'campaign_id': 'Reference to campaign',
                'sent_count': 'Emails sent',
                'open_count': 'Emails opened',
                'click_count': 'Links clicked',
                'bounce_count': 'Bounced emails'
            }
        },
        'ad_spend': {
            'description': 'Advertising expenditure',
            'columns': {
                'spend_id': 'Unique spend identifier',
                'campaign_id': 'Reference to campaign',
                'platform': 'Ad platform',
                'spend_date': 'Spend date',
                'amount': 'Amount spent',
                'impressions': 'Ad impressions',
                'clicks': 'Ad clicks'
            }
        },
        'conversions': {
            'description': 'Conversion tracking',
            'columns': {
                'conversion_id': 'Unique conversion identifier',
                'campaign_id': 'Reference to campaign',
                'lead_id': 'Reference to lead',
                'conversion_date': 'Conversion date',
                'conversion_type': 'Type of conversion',
                'conversion_value': 'Conversion value'
            }
        }
    },
    'operations_db': {
        'suppliers': {
            'description': 'Supplier information',
            'columns': {
                'supplier_id': 'Unique supplier identifier',
                'supplier_name': 'Supplier name',
                'contact_person': 'Contact person',
                'email': 'Supplier email',
                'phone': 'Supplier phone',
                'address': 'Supplier address',
                'city': 'City',
                'country': 'Country'
            }
        },
        'warehouses': {
            'description': 'Warehouse locations',
            'columns': {
                'warehouse_id': 'Unique warehouse identifier',
                'warehouse_name': 'Warehouse name',
                'location': 'Warehouse location',
                'capacity': 'Storage capacity',
                'manager_name': 'Manager name',
                'phone': 'Contact phone'
            }
        },
        'inventory': {
            'description': 'Current inventory levels',
            'columns': {
                'inventory_id': 'Unique inventory identifier',
                'warehouse_id': 'Reference to warehouse',
                'product_name': 'Product name',
                'sku': 'Stock keeping unit',
                'quantity': 'Current quantity',
                'reorder_level': 'Reorder threshold'
            }
        },
        'shipments': {
            'description': 'Shipment tracking',
            'columns': {
                'shipment_id': 'Unique shipment identifier',
                'warehouse_id': 'Origin warehouse',
                'order_reference': 'Order reference',
                'shipment_date': 'Shipment date',
                'delivery_date': 'Delivery date',
                'carrier': 'Shipping carrier',
                'tracking_number': 'Tracking number',
                'status': 'Shipment status'
            }
        },
        'returns': {
            'description': 'Product returns',
            'columns': {
                'return_id': 'Unique return identifier',
                'shipment_id': 'Reference to shipment',
                'return_date': 'Return date',
                'reason': 'Return reason',
                'status': 'Return status',
                'refund_amount': 'Refund amount'
            }
        }
    }
}
