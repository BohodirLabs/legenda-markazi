"""The four roles of the portal (TZ section 5, ARCHITECTURE.md section 3).

A role is a Django Group. One user can have several roles, but normally has one.
Permissions for each group are added in later stages, when the models they
protect exist (stores in Stage 1-4, analytics in Stage 6).
"""

SUPERADMIN = "superadmin"            # everything, manages users and roles
CONTENT_MANAGER = "content_manager"  # edits and hides any store content
TENANT = "tenant"                    # edits only their own store
ANALYST = "analyst"                  # reads reports, changes nothing

ALL_ROLES = (SUPERADMIN, CONTENT_MANAGER, TENANT, ANALYST)
