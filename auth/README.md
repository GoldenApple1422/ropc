# Example MovieDB

This is a very basic movie database, we want to update it to use a Resource Owner Password Credential Flow.

## API

There is only a single endpoint, `/movies` which returns jsonified list of all movies.
Currently it does not do any verification that the caller is authorized to the api,
it needs to be updated to verify JWTs.

After simple verification is being done, update the API to only return `movies` which
belong to the user who owns the token.

## Auth

 Currently the auth server support user credential verification.
 It needs to be updated to generate JWT as part of the ROPC flow.

## Frontend

 The Front End allows users to log in and call the movies endpoint.
 It will populate the movies container with the returned movies.

 Currently, no tokens are being stored or passed. It needs to be updated so that
 it will save tokens returned by the auth server, and pass them to the api when making calls.
