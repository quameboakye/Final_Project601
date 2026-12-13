# Final_Project601 – Development and Deployment Reflection

## 1. Introduction

The Final_Project601 assignment involved developing, testing, securing, containerizing, and deploying a full-stack FastAPI calculations application.

The application supports user authentication and the BREAD operations: Browse, Read, Edit, Add, and Delete. It uses PostgreSQL for persistent storage and provides a browser-based interface for managing calculations.

The final project was maintained in its own GitHub repository, separate from the original Module 14 project. This allowed the application to be extended and documented as an independent submission while preserving its development history.

## 2. Project Development Process

### Repository setup and application foundation

The work began by establishing the Final_Project601 repository and updating the project references and deployment configuration.

The application foundation included FastAPI, SQLAlchemy, PostgreSQL, Pydantic validation, JWT authentication, Jinja2 templates, and a Docker-based development environment.

Keeping the final project in a separate repository helped maintain a clear source-control history and distinguish the final submission from the original application foundation.

### Implementing exponentiation

A major development milestone was adding exponentiation as an additional calculation type.

The implementation required changes across several application layers:

- Calculation model and operation identity.
- Pydantic schema validation.
- API calculation handling.
- Dashboard operation selection.
- Edit-page calculation preview.
- Calculation detail display.
- Automated model, schema, and API tests.

Exponentiation accepts a base and an exponent. Testing included positive, zero, and negative exponents, as well as invalid inputs and updates.

This work demonstrated how a new feature must be integrated consistently across the data model, validation, API, frontend, and automated tests.

### Expanding automated tests

After implementing the feature, I expanded the test suite across several areas.

The work included additional calculation model tests, schema validation tests, authentication dependency tests, user authentication tests, JWT integration tests, application route tests, Redis integration tests, and user schema validation tests.

The final recorded local test run completed with 192 passed tests and one skipped test. Application coverage was 97%.

The dependency check also reported no broken requirements. One non-blocking deprecation warning remained in the test environment.

These results reinforced the importance of testing individual components as well as the interactions between application layers.

## 3. Challenges and Solutions

### Python and dependency compatibility

Managing Python and package compatibility was an important part of the development process.

The project uses Python 3.10, and dependency versions needed to remain compatible with the existing application. Earlier work with the application foundation had demonstrated that changing Python versions or upgrading packages without checking compatibility could introduce runtime problems.

I therefore used a dedicated Python 3.10 virtual environment and maintained pinned project dependencies.

### Dependency security vulnerabilities

The Docker image security scan identified two HIGH-severity findings associated with the pinned dnspython dependency.

Simply ignoring the findings or weakening the vulnerability scan would not have been an appropriate solution.

I investigated the affected functionality and implemented targeted security backports for DNS compression pointer-chain validation and WKS bitmap and service-number validation.

I added regression tests and an OpenVEX document to record the mitigation. The CI security job executes the regression tests and uses Trivy with the project's vulnerability threshold.

This challenge demonstrated that security remediation requires understanding the vulnerability, maintaining compatibility, testing the fix, and documenting the mitigation.

### Docker and deployment configuration

Docker and Docker Compose were used to run the application and PostgreSQL database in separate containers.

The deployment work included configuring environment variables, service dependencies, health checks, container networking, and a non-root application user.

The final image was published to Docker Hub with both a latest tag and a commit-specific tag. The workflow was configured to build for multiple platforms.

For final runtime verification, I ran the published image separately using a dedicated network and database volume. This kept the final-project test deployment separate from the Module 14 application running on its own ports.

### CI/CD configuration

The GitHub Actions workflow was organized into three dependent jobs:

1. **Test:** Installs dependencies and runs unit, integration, and end-to-end tests.
2. **Security:** Builds the Docker image, runs security regression tests, and performs Trivy scanning with OpenVEX.
3. **Deploy:** Publishes the image to Docker Hub after the preceding jobs succeed.

An early deployment issue involved Docker Hub authentication. I addressed the configuration by using a Docker Hub access token and the required GitHub repository secrets.

The successful workflow run confirmed that the Test, Security, and Deploy jobs could complete in sequence.

### Application and browser troubleshooting

During runtime testing, I encountered a template-rendering issue that caused an HTTP 500 response. Investigating the dependency versions and comparing the application behavior with the reference implementation helped identify the compatibility problem. The dependency configuration was corrected, after which the homepage returned HTTP 200.

I also checked application routes, container status, port mappings, health checks, and browser access while troubleshooting registration and application access.

These experiences reinforced the importance of diagnosing the application, dependency environment, container configuration, and browser behavior separately.

## 4. Final Application Verification

The published Docker image was pulled and run as an isolated deployment.

Browser and runtime checks included:

- Logging in and accessing the dashboard.
- Performing addition, subtraction, multiplication, and division.
- Creating an exponentiation calculation.
- Viewing individual calculation details.
- Editing an existing calculation.
- Deleting a calculation.
- Confirming rejection of invalid exponentiation input.
- Checking the application health endpoint.
- Opening the Swagger API documentation.

The exponentiation example using inputs 2 and 3 returned 8. Editing an exponentiation calculation also updated the existing record successfully, and deletion was confirmed.

A division-by-zero attempt was rejected and did not create a calculation history record. However, the frontend displayed an unformatted `[object Object]` error message. This remains a known user-interface error-display limitation.

The health endpoint returned `{"status":"ok"}` during the final deployment check.

The final recorded automated test results were 192 passed, one skipped, and 97% application coverage. The successful GitHub Actions workflow included all three configured jobs.

## 5. Lessons Learned

The project provided several important lessons:

1. **Incremental development:** Breaking the work into meaningful milestones made it easier to implement features, test changes, and maintain a useful Git history.
2. **Full-stack integration:** A feature must work across the model, validation, API, database, and frontend layers.
3. **Dependency management:** Package upgrades must be evaluated for compatibility with the existing Python environment.
4. **Security engineering:** Vulnerability findings should be investigated and addressed through tested mitigations rather than simply suppressing scanner results.
5. **Automated testing:** Unit, integration, end-to-end, and security regression tests provide different forms of confidence in the application.
6. **Containerization:** Docker and Docker Compose make application environments more repeatable and support isolated deployment verification.
7. **CI/CD:** Automated workflows connect testing, security checks, and image publishing into a consistent delivery process.
8. **Troubleshooting:** Diagnosing real dependency, browser, container, and deployment issues strengthened my practical software engineering skills.

## 6. Conclusion

Final_Project601 provided practical experience in developing and extending a full-stack application while maintaining a structured development and deployment process.

The project progressed from an established application foundation to an independent repository with an additional calculation type, expanded automated tests, targeted security mitigations, Docker deployment, and a multi-stage GitHub Actions workflow.

The final verification demonstrated successful automated testing, security scanning, Docker Hub publishing, and browser-based application functionality. The remaining frontend error-formatting limitation also highlighted the importance of refining user-facing error handling after core functionality is complete.

Overall, the project strengthened my understanding of the complete software development lifecycle, from implementation and testing through security, containerization, deployment, and documentation.
