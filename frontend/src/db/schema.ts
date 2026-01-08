import {integer, text, pgTable} from 'drizzle-orm/pg-core';

export const Topics = pgTable('topic', {
	id: integer("id").primaryKey().generatedAlwaysAsIdentity(),
	name: text("name"),
});

export const Message = pgTable('message', {
	id: integer("id").primaryKey().generatedAlwaysAsIdentity(),
	content: text("content"),
	topicId: integer("topic_id").references( () => Topics.id, {onDelete: 'cascade'} ).notNull(),
});
