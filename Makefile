-include .env

WORKSPACE_LOCATION="/Users/kaylum/Projects/MHCLG/epb-data-pipeline"
PROFILE_NAME="default"

test:
	uv run pytest tests

docker-test:
	docker run -i --rm \
    -v ~/.aws:/home/hadoop/.aws \
    -v $(WORKSPACE_LOCATION):/home/hadoop/workspace/ \
    --workdir /home/hadoop/workspace \
    -e AWS_PROFILE=$(PROFILE_NAME)\
    --name glue5_pytest \
    public.ecr.aws/glue/aws-glue-libs:5 \
    -c "python3 -m pytest tests/ --disable-warnings"