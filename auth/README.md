# Example MovieDB

This is a very basic movie database, we want to update it to use a Resource Owner Password Credential Flow.

## API

There is only a single endpoint, `/movies` which returns jsonified list of all movies.
Currently, it does verify the users JWT token with a public key.

Each user gets their own movies according to the user ID

## Auth

 Currently the auth server support user credential verification.
 It now generates a JWT token using a private key

## Frontend

 The Front End allows users to log in and call the movies endpoint.
 It will populate the movies container with the returned movies.

 Currently, tokens are being stored and passed to allow authorization from the api. 

## Start Guide

1. Generate a private key using the RSA algorithm

```
 openssl genrsa -out private_key.pem
```
2. Generate a public key from that private key

```
openssl rsa -in private_key.pem -pubout -out public_key.pem
```
3. Move the private_key.pem file to a4-ropc/auth/auth directory
```
mv private_key.pem a4-ropc/auth/auth
```

4. Move the public_key.pem file to a4-ropc/auth/api directory
```
mv public_key.pem a4-ropc/auth/api
```

5. Add a auth.env file to the a4-ropc/auth/auth directory containing the following

```
PRIVATE_KEY_PATH=private_key.pem
```
6. Add a api.env file to a4-ropc/auth/api directory containing the following

```
PUBLIC_KEY_PATH=public_key.pem
```

