# Module 14 – Development and Deployment Reflection

## 1. Introduction

The Module 14 project involved developing and deploying a FastAPI Calculations Application using the BREAD operations: Browse, Read, Edit, Add, and Delete.

The project provided practical experience with API development, database integration, authentication, automated testing, containerization, security scanning, and continuous integration and continuous deployment (CI/CD).

The main objective was to develop an application that could manage user calculations while following the project requirements and maintaining a reliable deployment process.

## 2. Key Development Experiences

### Application Development and Integration

One of the important experiences was working with FastAPI, SQLAlchemy, PostgreSQL, and Pydantic to develop the application.

The application supports user authentication and calculation management. Implementing the BREAD operations provided practical experience with the API operations required to create, retrieve, update, and delete calculation records.

I also worked with frontend templates using Jinja2 and Tailwind CSS to provide a user interface for interacting with the application.

This helped me understand how the frontend, API endpoints, authentication mechanisms, and database layer work together in a full-stack application.

### Database and Containerization

Docker and Docker Compose were important parts of the development and deployment process.

I configured the application and PostgreSQL database to run in separate containers and used Docker Compose to manage the services. This provided a consistent environment for running the application and its database.

Working with container configuration also improved my understanding of Dockerfiles, environment variables, container networking, health checks, and service dependencies.

## 3. Challenges Encountered and How They Were Addressed

### Python and Dependency Compatibility

One challenge involved managing Python package compatibility.

The project uses Python 3.10 and includes dependencies that require careful version management. In particular, the existing aioredis dependency created compatibility concerns with newer Python versions.

I maintained the Python 3.10 environment and worked within the project's dependency requirements rather than changing the Python version without considering compatibility.

This experience demonstrated the importance of checking package compatibility before upgrading Python or changing application dependencies.

### Dependency Security Vulnerabilities

Another significant challenge occurred during the Docker image security scan.

Trivy identified two HIGH-severity vulnerabilities associated with the project's pinned dnspython dependency, version 2.8.0. The available fixed releases introduced a Python version compatibility concern for this project.

Instead of simply ignoring the findings or weakening the security scan, I investigated the upstream security fixes and implemented targeted backports.

The changes addressed DNS compression pointer-chain validation and WKS bitmap and service-number validation.

I also added regression tests to verify the security fixes and created an OpenVEX document to explain why the identified vulnerabilities were considered mitigated in the project.

This demonstrated that dependency security requires more than installing the latest package version. Compatibility, vulnerability analysis, mitigation, and regression testing must all be considered.

### Automated Testing and Continuous Integration

Configuring the GitHub Actions workflow was another important part of the project.

The workflow was organized into three main stages:

- **Test:** Runs the project's automated tests, including unit, integration, and end-to-end tests.
- **Security:** Builds the Docker image, executes the dnspython security regression tests, and runs Trivy vulnerability scanning.
- **Deploy:** Publishes the Docker image to Docker Hub when the preceding stages pass.

During this process, I encountered workflow failures that required investigation. One deployment issue involved Docker Hub authentication because the GitHub Actions workflow required valid repository secrets.

I resolved the authentication configuration by creating a Docker Hub access token and configuring the required GitHub repository secrets.

This experience improved my understanding of CI/CD pipelines, GitHub Actions secrets, workflow dependencies, and automated image publishing.

### Docker Image Security

Securing the Docker image required additional attention.

I worked on the Dockerfile to use a non-root application user, configure the application health check, and address security scanner findings.

I also used Trivy to scan the built image and reviewed the results to distinguish active vulnerabilities from findings addressed through the documented mitigation.

The final security workflow retained the HIGH and CRITICAL severity threshold rather than weakening the scan requirements.

### Web Template and Registration Page Troubleshooting

During application testing, I encountered a template-rendering error that caused the homepage to return an HTTP 500 response. After comparing the dependency versions with the Module 14 reference implementation, I aligned FastAPI to version 0.115.8 and explicitly pinned Starlette to version 0.45.3. These changes resolved the template-rendering issue, and the homepage subsequently returned HTTP 200. I verified that the health endpoint also returned HTTP 200.

I also encountered a browser-access issue when opening the registration page. Chrome initially displayed a Not Found response, even though the registration route existed in the application. I checked the application routes, Docker container status, port mapping, and the page response using curl. The registration page returned HTTP 200 from the application. Opening the page in a fresh Chrome Incognito session resolved the browser access issue.

This experience reinforced the importance of checking application routes, dependency compatibility, container configuration, and browser sessions separately when troubleshooting web application problems. It also demonstrated the value of comparing the implementation against the Module 14 reference before changing application code.

## 4. Testing and Deployment Experience

Testing was an important part of confirming that the application worked as expected.

The project includes unit, integration, and end-to-end tests. The security regression tests also provide additional verification for the targeted dnspython backports.

Docker was used to build and run the application image, while Docker Compose supported local application and database services.

GitHub Actions automated the testing, security scanning, and deployment process. The successful workflow execution confirmed that the configured Test, Security, and Deploy stages could complete successfully.

The Docker Hub repository provides a location for the published application image, making the container available for deployment and testing outside the local development environment.

## 5. Lessons Learned

Several important lessons emerged from this project:

1. **Dependency management is important:** Package versions must be selected with consideration for Python compatibility and the requirements of the existing application.
2. **Security should be integrated into development:** Vulnerability scanning should be part of the development and deployment workflow rather than something performed only after an application is complete.
3. **Automated tests improve reliability:** Unit, integration, end-to-end, and security regression tests help identify problems before deployment.
4. **Containerization improves consistency:** Docker and Docker Compose provide a repeatable way to configure and run application services.
5. **CI/CD requires careful configuration:** GitHub Actions workflows, environment variables, repository secrets, and deployment permissions must be configured correctly.
6. **Troubleshooting develops practical skills:** Investigating dependency conflicts, security findings, Docker build issues, and workflow failures strengthened my ability to diagnose and resolve software engineering problems.

## 6. Conclusion

Overall, Module 14 provided valuable practical experience in developing, testing, securing, containerizing, and deploying a FastAPI application.

The most challenging aspects were managing dependency compatibility, addressing security vulnerabilities without weakening the project's security requirements, and configuring the GitHub Actions deployment workflow.

Working through these challenges improved my understanding of modern software development practices, particularly automated testing, container security, dependency management, and CI/CD.

The project also demonstrated the importance of treating software development as a complete process that extends beyond writing application code to include testing, security validation, deployment, and documentation.
