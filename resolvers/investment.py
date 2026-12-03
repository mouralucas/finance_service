from ariadne import MutationType, QueryType
from graphql import GraphQLResolveInfo
from rolf_common.util.graphql_input_validation import validate_graphql_input

from schemas.request.investment import (
    CreateStatementRequest,
    GetInvestmentByIdRequest,
    GetInvestmentRequest,
    GetObjectiveRequest,
    GetPerformanceRequest,
    GetStatementByIdRequest,
    GetStatementMetadata,
    GetStatementsRequest,
    UpdateStatementRequest,
)
from services.investment import InvestmentService
from services.investment_deprecated import InvestmentServiceDeprecated


# Investment resolvers
@validate_graphql_input(GetInvestmentRequest)
async def get_investments_resolver(
    _, info: GraphQLResolveInfo, params: GetInvestmentRequest
):
    investments = await InvestmentServiceDeprecated(
        session=info.context["session"], user=info.context["user"]
    ).get_investments(params=params)

    return investments


@validate_graphql_input(GetInvestmentByIdRequest)
async def get_investment_by_id_resolver(_, info, params: GetInvestmentByIdRequest):
    investment = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_investment_by_id(id=params.id)

    return investment


# Statement resolvers
@validate_graphql_input(CreateStatementRequest)
async def create_statement_resolver(
    _, info: GraphQLResolveInfo, statement: CreateStatementRequest
):
    result = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).create_statement(input_statement=statement)

    return result


@validate_graphql_input(UpdateStatementRequest)
async def update_statement_resolver(
    _, info: GraphQLResolveInfo, statement: UpdateStatementRequest
) -> dict:
    result = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).update_statement(input_statement=statement)

    return result


@validate_graphql_input(GetStatementsRequest)
async def get_investment_statements_resolver(
    _, info: GraphQLResolveInfo, params: GetStatementsRequest
):
    statements = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_statements(params=params)

    return statements


@validate_graphql_input(GetStatementByIdRequest)
async def get_investment_statement_by_id(
    _, info: GraphQLResolveInfo, params: GetStatementByIdRequest
):
    statement = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_statement(id=params.id)

    return statement


@validate_graphql_input(GetStatementMetadata)
async def get_statement_metadata_resolver(
    _, info: GraphQLResolveInfo, params: GetStatementMetadata
):
    metadata = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_statement_metadata(investment_id=params.investment_id)

    return metadata


# Outro resolvers
@validate_graphql_input(GetPerformanceRequest)
async def get_investment_performance_resolver(
    _, info: GraphQLResolveInfo, params: GetPerformanceRequest
):
    performance = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_performance(params=params)

    return performance


async def get_invesment_summary():
    pass


@validate_graphql_input(GetObjectiveRequest)
async def get_investment_objectives(
    _, info: GraphQLResolveInfo, params: GetObjectiveRequest
):
    objectives = await InvestmentService(
        session=info.context["session"], user=info.context["user"]
    ).get_objectives(params=params)

    return objectives if objectives else []


async def get_investment_types(_, info: GraphQLResolveInfo):
    return await InvestmentServiceDeprecated(
        session=info.context["session"], user=info.context["user"]
    ).get_investment_types()


# Binders
def bind_investment_resovlers(query: QueryType, mutation: MutationType):
    query.set_field("getInvestments", resolver=get_investments_resolver)
    query.set_field("getInvestmentById", resolver=get_investment_by_id_resolver)
    query.set_field(
        "getInvestmentPerformance", resolver=get_investment_performance_resolver
    )
    query.set_field("getInvestmentSummary", resolver=get_invesment_summary)
    query.set_field("getStatementMetadata", resolver=get_statement_metadata_resolver)
    query.set_field(
        "getInvestmentStatements", resolver=get_investment_statements_resolver
    )
    query.set_field(
        "getInvestmentStatementById", resolver=get_investment_statement_by_id
    )
    query.set_field("getInvestmentObjectives", resolver=get_investment_objectives)
    query.set_field("getInvestmentTypes", resolver=get_investment_types)

    # Mutations
    mutation.set_field("createInvestmentStatement", resolver=create_statement_resolver)
    mutation.set_field("updateInvestmentStatement", resolver=update_statement_resolver)
