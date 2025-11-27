#!/bin/bash

BASE_URL="http://localhost:8000/api/users"

echo "1. Registering a new user..."
curl -s -X POST "$BASE_URL/register/" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password123", "password_confirm": "password123"}' | grep "username"
echo ""

echo "2. Logging in..."
TOKEN=$(curl -s -X POST "$BASE_URL/login/" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "password123"}' | jq -r '.token')
echo "Token: $TOKEN"

if [ "$TOKEN" == "null" ]; then
    echo "Login failed"
    exit 1
fi

echo "3. Getting profile..."
curl -s -X GET "$BASE_URL/profile/" \
  -H "Authorization: Token $TOKEN" | grep "testuser"
echo ""

echo "4. Updating profile..."
curl -s -X PATCH "$BASE_URL/profile/" \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"first_name": "Test", "last_name": "User"}' | grep "Test"
echo ""

echo "5. Admin creating a user..."
# Login as admin to get token
ADMIN_TOKEN=$(curl -s -X POST "$BASE_URL/login/" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "adminpass"}' | jq -r '.token')
echo "Admin Token: $ADMIN_TOKEN"

curl -s -X POST "$BASE_URL/admin/users/create/" \
  -H "Authorization: Token $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"username": "createdbyadmin", "email": "admincreated@example.com", "password": "password123", "first_name": "Admin", "last_name": "Created"}' | grep "createdbyadmin"
echo ""

echo "6. Admin deactivating a user..."
# Get ID of created user. We need to fetch the ID of 'testuser' first.
USER_ID=$(curl -s -X GET "$BASE_URL/profile/" -H "Authorization: Token $TOKEN" | jq -r '.id')
echo "Deactivating user ID: $USER_ID"

curl -s -X POST "$BASE_URL/admin/users/$USER_ID/deactivate/" \
  -H "Authorization: Token $ADMIN_TOKEN" 
echo ""

echo "7. Verify deactivation (Login should fail)..."
curl -s -X POST "$BASE_URL/login/" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "password123"}'
echo ""
